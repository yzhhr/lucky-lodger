"""PPO learner. Same losses and settings as the run that made the checkpoint, written again in a short form (one device)."""
import math
from dataclasses import dataclass

import numpy as np
import torch
import torch.nn.functional as F

from . import spec as S
from .net import VALUE_SCALE


@dataclass
class Config:
    iter_rows: int = 77824        # rows of whole games per iteration (one pass over them)
    minibatch: int = 8192
    lam: float = 0.95             # GAE; gamma = 1
    clip: float = 0.2
    dual_clip: float = 3.0        # lower bound for bad actions whose probability has grown a lot
    ent: float = 0.003
    v_coef: float = 0.5
    win_coef: float = 0.25
    q_coef: float = 1.0
    shaped_coef: float = 0.25     # weight of the shaped rewards ...
    shaped_start: float = 0.25    # ... at the beginning; a run from random weights starts at 1
    shaped_fade: float = 3.0e9    # ... and falls linearly to shaped_coef over this many rows
    lr: float = 1e-4
    lr_min: float = 1e-5
    lr_max: float = 1.5e-4
    kl_target: float = 0.01       # LR x 1.5 below half of it, / 1.5 above twice of it
    warmup: int = 300             # updates
    wd: float = 1e-4              # weight matrices only
    adam_eps: float = 1e-5
    grad_clip: float = 1.0
    ema: float = 0.998            # the averaged weights are what is evaluated and released
    max_stale: int = 600          # rows played with weights older than this many updates are dropped from the losses
    sure: float = 0.9             # rows whose action had at least this probability ...
    sure_keep: float = 0.2        # ... are kept with this probability (value loss weighted by 1 / 0.2)


def gae(r, v, boot, lam):
    """one game: rewards and values per row, value after the last row -> advantages"""
    nxt = np.append(v[1:], boot)
    out, a = np.zeros_like(v), 0.0
    for t in range(len(v) - 1, -1, -1):
        a = r[t] + nxt[t] - v[t] + lam * a
        out[t] = a
    return out


def losses(net, b, c):
    """b = tensors of one minibatch -> loss, statistics"""
    lg, adv_head, vl, ev, wl = net.train_forward(b["x"], b["acts"], b["mult"])
    legal = b["mult"] > 0
    logm = torch.where(legal, torch.log(b["mult"].clamp_min(1.0)), torch.zeros_like(lg))
    lg = torch.where(legal, lg, torch.full_like(lg, -1e30))
    lq = lg - torch.logsumexp(lg + logm, -1, keepdim=True)
    p = torch.where(legal, lq, torch.full_like(lq, -1e30)).exp() * b["mult"]
    ent = -(p * torch.where(legal, lq, torch.zeros_like(lq))).sum(-1).mean()
    take = lambda x: x.gather(1, b["k"][:, None]).squeeze(1)
    lr = (take(lq) - b["logp"]).clamp(-20, 20)
    ratio, A = lr.exp(), b["A"]
    sur = torch.min(ratio * A, ratio.clamp(1 - c.clip, 1 + c.clip) * A)
    pg = -torch.where(A < 0, torch.max(sur, c.dual_clip * A), sur).mean()
    w = b["w"] / b["w"].sum()
    v = (w * net.value_ce(vl, b["y"])).sum()
    win = (w * F.binary_cross_entropy_with_logits(wl, b["won"], reduction="none")).sum()
    q = (w * (ev + take(adv_head) - b["y"]) ** 2).sum()  # Q(taken action) towards the same return: makes the net usable in a search
    loss = pg - c.ent * ent + c.v_coef * v + c.win_coef * win + c.q_coef * q
    return loss, dict(pg=pg.item(), entropy=ent.item(), value=v.item(), win=win.item(), q=q.item(), kl=(ratio - 1 - lr).mean().item())


class Learner:
    def __init__(self, net, cfg=None, device="cpu"):
        self.c, self.net, self.device = cfg or Config(), net.to(device), device
        mats = [p for n, p in net.named_parameters() if p.dim() >= 2 and n not in ("role.weight", "ident.weight", "act_emb.weight")]
        ids = {id(p) for p in mats}
        rest = [p for p in net.parameters() if id(p) not in ids]
        self.opt = torch.optim.AdamW([dict(params=mats, weight_decay=self.c.wd), dict(params=rest, weight_decay=0.0)], lr=self.c.lr, eps=self.c.adam_eps)
        self.ema = {k: v.detach().clone() for k, v in net.state_dict().items()}
        self.lr, self.updates, self.seen = self.c.lr, 0, 0

    @torch.no_grad()
    def _values(self, X):
        keys = lambda x: self.net.keys_fixed(x, self.net.arch["T"])
        out = []
        for i in range(0, len(X), self.c.minibatch):
            x = X[i:i + self.c.minibatch].to(self.device)
            out.append(self.net.heads_global(self.net.trunk(x, *keys(x))[:, 0])[1].cpu())
        return torch.cat(out).double().numpy()

    def _legal(self, rows):
        """legal lists -> distinct ids and how often each occurs (two equal offers are two ways to the same id)"""
        u = [np.unique(r["ids"], return_counts=True) for r in rows]
        A = max(len(x) for x, _ in u)
        acts, mult = np.zeros((len(rows), A), np.int64), np.zeros((len(rows), A), np.float32)
        k = np.zeros(len(rows), np.int64)
        for i, (r, (x, n)) in enumerate(zip(rows, u)):
            acts[i, :len(x)], acts[i, len(x):], mult[i, :len(x)] = x, x[0], n
            k[i] = np.searchsorted(x, r["ids"][r["k"]])
        return acts, mult, k

    def iterate(self, games, rng):
        """one PPO iteration over whole games"""
        c = self.c
        rows = [r for g in games for r in g["rows"]]
        X = torch.from_numpy(np.stack([r["x"] for r in rows]))
        v = self._values(X)  # fresh values with the present weights, not the ones stored by the actors
        shaped = c.shaped_coef + (c.shaped_start - c.shaped_coef) * max(0.0, 1 - self.seen / c.shaped_fade)
        self.seen += len(rows)
        r = np.array([shaped * r["shaped"] + r["win"] for r in rows]) / VALUE_SCALE
        A, i = np.zeros(len(rows)), 0
        for g in games:
            n = len(g["rows"])
            A[i:i + n] = gae(r[i:i + n], v[i:i + n], 0.0 if g["boot"] is None else g["boot"] / VALUE_SCALE, c.lam)
            i += n
        y = A + v
        won = np.concatenate([np.full(len(g["rows"]), g["win_label"]) for g in games])
        logp = np.array([r["logp"] for r in rows])
        sure = logp >= math.log(c.sure)
        keep = (self.updates - np.array([r["ver"] for r in rows]) <= c.max_stale) & (~sure | (rng.random(len(rows)) < c.sure_keep))
        idx = np.flatnonzero(keep)
        A = (A - A[idx].mean()) / (A[idx].std() + 1e-8)
        acts, mult, k = self._legal(rows)
        f = lambda a, t=torch.float32: torch.as_tensor(a, dtype=t)
        D = dict(x=X, acts=f(acts, torch.long), mult=f(mult), k=f(k, torch.long), logp=f(logp), A=f(A), y=f(y), won=f(won), w=f(np.where(sure, 1 / c.sure_keep, 1.0)))
        idx = rng.permutation(idx)
        stats, first = [], None
        for part in np.array_split(idx, max(1, math.ceil(len(idx) / c.minibatch))):
            b = {n: t[part].to(self.device) for n, t in D.items()}
            first = b if first is None else first
            for g in self.opt.param_groups:
                g["lr"] = self.lr * min(1.0, (self.updates + 1) / c.warmup)
            loss, s = losses(self.net, b, c)
            self.opt.zero_grad(set_to_none=True)
            loss.backward()
            gn = torch.nn.utils.clip_grad_norm_(self.net.parameters(), c.grad_clip)
            if not torch.isfinite(gn):
                continue  # never let one bad batch into the weights
            self.opt.step()
            self.updates += 1
            with torch.no_grad():
                for n, t in self.net.state_dict().items():
                    self.ema[n].lerp_(t, 1 - c.ema) if t.is_floating_point() else self.ema[n].copy_(t)
            stats.append(s)
        with torch.no_grad():
            kl = losses(self.net, first, c)[1]["kl"]  # how far this iteration moved the policy
        self.lr = max(c.lr_min, self.lr / 1.5) if kl > 2 * c.kl_target else min(c.lr_max, self.lr * 1.5) if kl < c.kl_target / 2 else self.lr
        out = {n: float(np.mean([s[n] for s in stats])) for n in stats[0]}
        fresh = [g["win_label"] for g in games if g["fresh"]]
        ev = 1 - np.var(y - v) / max(np.var(y), 1e-12)
        return dict(out, kl_update=kl, lr=self.lr, rows=len(rows), kept=len(idx), games=len(games), win_fresh=float(np.mean(fresh)) if fresh else None, explained=float(ev))
