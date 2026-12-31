"""The network: a small entity transformer (1.66 M parameters) with pointer actions, a distributional value head and a win head.

Tokens: one global token (scalars, board, fine print, ...), one prompt token, one token per owned symbol type, owned item, offered symbol /
item, button and reel. Every legal action is scored from its source token, its target token, the global token and its own embedding.

Value units: the network works in reward / 10. At one and the same state a win is worth about 26 reward units more than a loss (the win reward
plus a bonus for coins, see env.reward).
"""
import math
import warnings

import torch
from torch import nn
from torch.nn import functional as F

from . import spec as S

VALUE_SCALE = S.VALUE_SCALE
ARCH = dict(d=128, L=4, heads=4, ff=512, T=128, La=64)  # width, layers, heads, FFN width, largest token / legal-action count in training
BINS, V_LO, V_STEP, SIGMA_BINS = 68, -1.0, 0.09, 0.85   # value support: -1.0 .. 5.03 network units in steps of 0.09
OFF = -1e30
FI, AC, KY = S.F, S.A, S.K
ROLE = dict(symbol=2, item=3, cell=4, offer_symbol=5, offer_item=6, button=7, reel=8)  # 0 = global, 1 = prompt
IDENT = dict(symbol=1, item=1 + S.NS, cell=1 + S.NS + S.NI, offer_symbol=1, offer_item=1 + S.NS)
IDENT["reel"] = IDENT["cell"] + S.NC
IDENT["button"] = IDENT["reel"] + S.NR
N_IDENT = IDENT["button"] + S.NB


def symlog(x):
    return torch.sign(x) * torch.log1p(x.abs())


def _tables():
    """per token key: role, identity, up to 4 attribute features, 12 symbol-state features, fine-print-target feature; per action: source / target key"""
    pad = S.N_BASE
    role, ident = torch.zeros(S.N_KEY, dtype=torch.long), torch.zeros(S.N_KEY, dtype=torch.long)
    attr = torch.full((S.N_KEY, 4), pad, dtype=torch.long)
    state = torch.full((S.N_KEY, S.STATE_K), S.NS * S.STATE_K, dtype=torch.long)
    fpt = torch.full((S.N_KEY,), S.NS + S.NI, dtype=torch.long)
    role[1] = 1
    feats = dict(symbol=("symbol_present", "symbol_count"), item=("item_present", "item_disabled", "item_count", "item_saved"),
                 offer_symbol=("offer_symbol",), offer_item=("offer_item",), button=("button",))
    for name, (k0, n) in S.KEYS.items():
        ids, sl = torch.arange(n), slice(k0, k0 + n)
        role[sl], ident[sl] = ROLE[name], IDENT[name] + ids
        for c, f in enumerate(feats.get(name, ())):
            attr[sl, c] = FI[f] + ids
        if name == "symbol":
            state[sl] = ids[:, None] * S.STATE_K + torch.arange(S.STATE_K)[None]
        if name in ("symbol", "offer_symbol"):
            fpt[sl] = ids
        if name in ("item", "offer_item"):
            fpt[sl] = S.NS + ids
    source = torch.ones(S.N_ACT, dtype=torch.long)  # the prompt token, except spin / open_removal: the global token
    source[:2] = 0
    target = source.clone()
    for act, key in (("button", "button"), ("pick_symbol", "offer_symbol"), ("pick_item", "offer_item"), ("remove", "symbol"),
                     ("toggle_item", "item"), ("use_item", "item"), ("select_cell", "cell"), ("select_reel", "reel")):
        a0, n = S.ACTIONS[act]
        target[a0:a0 + n] = KY[key] + torch.arange(n)
    return dict(roles=role, identities=ident, features=attr, s2_st=state, s2_ft=fpt, source=source, target=target)


class Block(nn.Module):
    """pre-LN block; queries and keys are RMS-normalised with a learned gain, which keeps the attention logits bounded"""

    def __init__(self, d, heads, ff):
        super().__init__()
        self.h, self.hd = heads, d // heads
        self.n1, self.n2 = nn.LayerNorm(d), nn.LayerNorm(d)
        self.qkv, self.proj = nn.Linear(d, 3 * d), nn.Linear(d, d)
        self.qg, self.kg = nn.Parameter(torch.ones(self.hd)), nn.Parameter(torch.ones(self.hd))
        self.ff1, self.ff2 = nn.Linear(d, ff), nn.Linear(ff, d)

    @staticmethod
    def rms(x, g):
        return x * torch.rsqrt(x.float().pow(2).mean(-1, keepdim=True) + 1e-6).to(x.dtype) * g.to(x.dtype)

    def forward(self, x, mask):
        B, T, d = x.shape
        q, k, v = self.qkv(self.n1(x)).view(B, T, 3, self.h, self.hd).permute(2, 0, 3, 1, 4).unbind(0)
        a = F.scaled_dot_product_attention(self.rms(q, self.qg), self.rms(k, self.kg), v, attn_mask=mask)
        x = x + self.proj(a.transpose(1, 2).reshape(B, T, d))
        return x + self.ff2(F.gelu(self.ff1(self.n2(x)), approximate="tanh"))


class StageHead(nn.Module):
    """Where will this game end? One hazard per stage: rent 1 to 12, then the landlord fight. Fitted after training on games of the `default` tier; the
    policy does not use it. See docs/win-prediction.md."""

    def __init__(self, d, hidden=64, stages=13):
        super().__init__()
        self.f1, self.f2 = nn.Linear(d, hidden), nn.Linear(hidden, stages)

    def forward(self, z, dense):
        """z = normalised global token -> P(win) [B], P(the game ends at stage k) [B, 13]; together they sum to 1"""
        h = self.f2(F.gelu(self.f1(z), approximate="tanh")).float()
        r = FI["rents_paid"]
        todo = torch.cat((dense[:, r:r + 12], dense[:, r + 12:r + 16].sum(1, keepdim=True)), 1).cumsum(1)  # 1 from the current stage on
        alive = -F.softplus(h) * todo  # = logsigmoid(-h), which onnxruntime turns into NaN when h is large
        cum = alive.cumsum(1)
        return cum[:, -1].exp(), torch.sigmoid(h) * todo * (cum - alive).exp()


class Net(nn.Module):
    def __init__(self, arch=None):
        super().__init__()
        self.arch = dict(ARCH, **(arch or {}))
        d, L = self.arch["d"], self.arch["L"]
        for k, t in _tables().items():
            self.register_buffer(k, t, persistent=False)
        lin0 = lambda n: nn.Linear(n, d, bias=False)
        n_prompt = S.NP + 1
        self.n_glob = S.N_BASE - n_prompt - (2 * S.NS + 4 * S.NI) - (S.NS + S.NI + S.NB)
        self.role, self.ident = nn.Embedding(9, d), nn.Embedding(N_IDENT, d)
        self.attr = nn.Linear(4, d)
        self.glob_in, self.prompt_in = nn.Linear(self.n_glob, d), nn.Linear(n_prompt, d)
        # inputs that were added during training; each started from zero weights, so adding it did not change the policy
        self.ss_in, self.rx_in, self.ds_in = lin0(S.NC + 1), lin0(15), lin0(S.NI + S.NS + 1)
        self.st_in, self.fp_in = lin0(S.STATE_K), lin0(S.NS + S.NI)
        self.fpt_u = nn.Parameter(torch.zeros(d))
        self.in_norm = nn.LayerNorm(d)
        self.blocks = nn.ModuleList(Block(d, self.arch["heads"], self.arch["ff"]) for _ in range(L))
        self.out_norm = nn.LayerNorm(d)
        # policy (pointer) head: logit and advantage per legal action
        self.act_emb = nn.Embedding(S.N_ACT, d)
        self.act_ref, self.act_ctx = nn.Linear(2 * d, d, bias=False), nn.Linear(d, d, bias=False)
        self.ptr1, self.ptr2 = nn.Linear(d, d), nn.Linear(d, 2)
        # item switches: logit relative to the best ordinary action; removal macro: extra terms per symbol
        self.tog_off, self.tog_en = nn.Parameter(torch.full((S.NI,), math.log(math.e - 1))), nn.Parameter(torch.full((S.NI,), 0.5))
        self.tog_u, self.rm_b, self.rm_u = nn.Parameter(torch.zeros(d)), nn.Parameter(torch.zeros(S.NS)), nn.Parameter(torch.zeros(d))
        # value head (HL-Gauss classification) and win head
        self.v1, self.v2 = nn.Linear(d, d), nn.Linear(d, BINS)
        self.w1, self.w2 = nn.Linear(d, 64), nn.Linear(64, 1)
        self.stage = None  # StageHead; only in the released checkpoint
        c = V_LO + torch.arange(BINS, dtype=torch.float32) * V_STEP
        self.register_buffer("centres", c)
        self.register_buffer("cuts", c[:-1] + V_STEP / 2)
        self._init()

    def _init(self):
        for m in self.modules():
            if isinstance(m, (nn.Linear, nn.Embedding)):
                nn.init.normal_(m.weight, std=0.02)
                if getattr(m, "bias", None) is not None:
                    nn.init.zeros_(m.bias)
        with torch.no_grad():
            self.ident.weight[0].zero_()
            for b in self.blocks:
                for m in (b.proj, b.ff2):
                    nn.init.normal_(m.weight, std=0.02 / math.sqrt(2 * len(self.blocks)))
            nn.init.normal_(self.act_emb.weight, std=0.5)  # actions must be distinguishable at birth
            for m in (self.w2, self.ss_in, self.rx_in, self.ds_in, self.st_in, self.fp_in):
                m.weight.zero_()
            self.w2.bias.zero_()

    # ---- tokens
    def keys_fixed(self, X, T):
        """[B, T] token keys (ascending, active ones first) and the mask of active ones"""
        B, dev = X.shape[0], X.device
        on = lambda f: X[:, FI[f]:FI[f] + S.FEATURES[f][1]] != 0
        fix = lambda n, v: torch.full((B, n), v, dtype=torch.bool, device=dev)
        act = torch.cat((fix(2, True), on("symbol_present"), on("item_present"), fix(S.NC, False), on("offer_symbol"), on("offer_item"), on("button"), fix(S.NR, True)), 1)
        ar = torch.arange(S.N_KEY, device=dev)
        srt = torch.sort(torch.where(act, ar, ar + S.N_KEY), dim=1)[0][:, :T]
        valid = srt < S.N_KEY
        return torch.where(valid, srt, srt - S.N_KEY), valid

    def trunk(self, X, keys, valid):
        B, T = keys.shape
        base = X[:, :S.N_BASE]
        cut = lambda a, n: X[:, FI[a]:FI[a] + n]
        attrs = F.pad(base, (0, 1)).gather(1, self.features[keys].flatten(1)).view(B, T, 4)
        tok = self.role(self.roles[keys]) + self.ident(self.identities[keys]) + self.attr(symlog(attrs))
        st, fp = cut("symbol_state", S.NS * S.STATE_K), cut("fine_print_symbol", S.NS + S.NI)
        tok = tok + self.st_in(F.pad(st, (0, 1)).gather(1, self.s2_st[keys].flatten(1)).view(B, T, S.STATE_K))
        tok = tok + F.pad(fp, (0, 1)).gather(1, self.s2_ft[keys]).unsqueeze(-1) * self.fpt_u
        p0, b0, o0 = FI["prompt"], FI["board"], FI["offer_symbol"]
        g = self.glob_in(symlog(torch.cat((X[:, :p0], X[:, FI["fourier"]:S.N_BASE], X[:, b0:o0]), -1)))
        g = g + self.ss_in(symlog(cut("swap_selected", S.NC + 1))) + self.rx_in(cut("train_loss_reward", 15)) + self.ds_in(cut("destroyed_item", S.NI + S.NS + 1)) + self.fp_in(fp)
        special = torch.stack((g, self.prompt_in(symlog(cut("prompt", S.NP + 1)))), 1)
        h = self.in_norm(torch.cat((tok[:, :2] + special, tok[:, 2:]), 1))
        for b in self.blocks:
            h = b(h, valid[:, None, None, :])
        return self.out_norm(h)

    # ---- heads
    def ln(self, x):
        return F.layer_norm(x.float(), (self.arch["d"],))

    def heads_global(self, g):
        """global token -> value logits [B, 68], E[V] in network units, win logit"""
        z = self.ln(g)
        vl = self.v2(F.gelu(self.v1(z), approximate="tanh")).float()
        return vl, (vl.softmax(-1) * self.centres).sum(-1), self.w2(F.gelu(self.w1(z), approximate="tanh")).float().squeeze(-1)

    def score(self, src, tgt, g, acts):
        a = self.ln(self.act_emb(acts) + self.act_ref(torch.cat((src, tgt), -1)) + self.act_ctx(g)).to(src.dtype)
        return self.ptr2(F.gelu(self.ptr1(a), approximate="tanh")).float().unbind(-1)

    def policy(self, X, h, keys, valid, acts, mult):
        """acts [B, A] action ids, mult [B, A] how often each stands in the legal list (0 = padding) -> logits, advantages [B, A]"""
        d = h.shape[-1]
        k = torch.where(valid, keys, torch.full_like(keys, -1))
        src = self.source[acts]
        hit = self.target[acts].unsqueeze(-1) == k.unsqueeze(1)
        tgt = torch.where(hit.any(-1), hit.to(torch.int64).argmax(-1), src)  # a target without a token (board cells) falls back to the source
        take = lambda i: h.gather(1, i.unsqueeze(-1).expand(-1, -1, d))
        ht, g = take(tgt), h[:, :1].expand(-1, acts.shape[1], -1)
        raw, adv = self.score(take(src), ht, g, acts)
        legal, u = mult > 0, self.ln(ht)
        # removal macro: on the main screen, "remove X" = logit of open_removal + log-softmax over the removable symbols + small extras
        r0 = AC["remove"]
        rem = (acts >= r0) & (acts < r0 + S.NS) & legal & (X[:, FI["prompt"] + S.PROMPT_ID["removal_token_prompt"]][:, None] == 0)
        opn, _ = self.score(g, g, g, torch.full_like(acts, AC["open_removal"]))
        lse = torch.logsumexp(torch.where(rem, raw + torch.log(mult.clamp_min(1.0)), torch.full_like(raw, OFF)), -1, keepdim=True)
        lg = torch.where(rem, opn, raw)
        # item switches: best ordinary logit + a learned offset per item
        t0 = AC["toggle_item"]
        tog, it = (acts >= t0) & (acts < t0 + S.NI), (acts - t0).clamp(0, S.NI - 1)
        m = torch.where(tog | ~legal, torch.full_like(lg, float("-inf")), lg).amax(-1, keepdim=True)
        m = torch.where(torch.isfinite(m), m, torch.zeros_like(m))
        dis = X[:, FI["item_disabled"]:FI["item_disabled"] + S.NI].gather(1, it) != 0
        lg = torch.where(tog, m + torch.where(dis, self.tog_en[it], F.softplus(self.tog_off[it]) - 10.0) + (u * self.tog_u).sum(-1), lg)
        rl = opn + raw - lse + self.rm_b[(acts - r0).clamp(0, S.NS - 1)] + (u * self.rm_u).sum(-1)
        return torch.where(rem, rl, lg), adv

    def forward(self, dense, token_keys, acts, mult=None):
        """inference signature of the ONNX file: -> logits [B, A], value [B], q [B, A] (both network units), win logit [B];
        with a StageHead also win_default [B] and death_by_stage [B, 13], probabilities"""
        cell = (token_keys >= KY["cell"]) & (token_keys < KY["offer_symbol"])
        valid = (token_keys >= 0) & ~cell
        keys = torch.where(valid, token_keys, torch.zeros_like(token_keys))
        h = self.trunk(dense, keys, valid)
        _, ev, win = self.heads_global(h[:, 0])
        lg, adv = self.policy(dense, h, keys, valid, acts, torch.ones_like(acts, dtype=torch.float32) if mult is None else mult)
        out = lg, ev, ev[:, None] + adv, win
        return out if self.stage is None else out + self.stage(self.ln(h[:, 0]), dense)

    def train_forward(self, dense, acts, mult):
        """-> logits, advantages, value logits, E[V], win logit; token keys come from the inputs"""
        keys, valid = self.keys_fixed(dense, self.arch["T"])
        h = self.trunk(dense, keys, valid)
        vl, ev, win = self.heads_global(h[:, 0])
        lg, adv = self.policy(dense, h, keys, valid, acts, mult)
        return lg, adv, vl, ev, win

    def value_ce(self, vl, y):
        """HL-Gauss loss: cross-entropy against a Gaussian (0.85 bins wide) around y, y in network units"""
        c = 0.5 * (1 + torch.erf((self.cuts[None] - y.float()[:, None]) / (math.sqrt(2) * SIGMA_BINS * V_STEP)))
        t = torch.cat((c[:, :1], c[:, 1:] - c[:, :-1], 1 - c[:, -1:]), -1)
        return -(t * vl.log_softmax(-1)).sum(-1)


def load(path, device="cpu"):
    """a trainable net from policy.pt (written by `save`) or from an ONNX file written by `export_onnx`, which keeps the weights under their own names"""
    if str(path).endswith(".onnx"):
        import onnx
        from onnx import numpy_helper
        m = onnx.load(path)
        sd = {t.name: torch.from_numpy(numpy_helper.to_array(t).copy()) for t in m.graph.initializer}
        L = 1 + max(int(k.split(".")[1]) for k in sd if k.startswith("blocks."))
        d, hd = sd["role.weight"].shape[1], sd["blocks.0.qg"].shape[0]
        net = Net(dict(d=d, L=L, heads=d // hd, ff=sd["blocks.0.ff1.weight"].shape[0]))
        if "stage.f1.weight" in sd:
            net.stage = StageHead(d, sd["stage.f1.weight"].shape[0])
        own = net.state_dict()
        net.load_state_dict({k: sd.get(k, v) for k, v in own.items()})
        missing = [k for k, _ in net.named_parameters() if k not in sd]
        if missing:
            raise ValueError(f"{path} has no weights named {missing[:4]}; only files written by export_onnx can be loaded")
        return net.to(device)
    c = torch.load(path, map_location=device, weights_only=True)
    net = Net({k: v for k, v in c.get("arch", {}).items() if k in ARCH})
    if "stage.f1.weight" in c["sd"]:
        net.stage = StageHead(net.arch["d"], c["sd"]["stage.f1.weight"].shape[0])
    net.load_state_dict(c["sd"])
    return net.to(device)


def save(net, path):
    torch.save(dict(arch=net.arch, sd={k: v.detach().cpu() for k, v in net.state_dict().items()}), path)


def export_onnx(net, path):
    net = net.cpu().eval()
    ex = (torch.zeros(2, S.N_IN), torch.tensor([[0, 1, 2, 844, 845, 846, 847, 848], [0, 1, 844, 845, 846, 847, 848, -1]]), torch.tensor([[0, 34, 1071], [2, 824, 429]]))
    b = {0: "batch"}
    names = ["logits", "value", "q", "win"] + (["win_default", "death_by_stage"] if net.stage is not None else [])
    ax = dict(dense=b, token_keys={0: "batch", 1: "tokens"}, acts={0: "batch", 1: "legal"}, logits={0: "batch", 1: "legal"}, value=b, q={0: "batch", 1: "legal"}, win=b)
    ax.update({k: b for k in names[4:]})
    with torch.no_grad(), warnings.catch_warnings():
        warnings.simplefilter("ignore")
        torch.onnx.export(net, ex, path, dynamo=False, opset_version=17, do_constant_folding=False, input_names=["dense", "token_keys", "acts"], output_names=names, dynamic_axes=ax)
