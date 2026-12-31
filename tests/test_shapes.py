"""Shape and self-consistency checks with random inputs and the toy game. Nothing here says anything about the real game."""
import os
import sys
import tempfile

import numpy as np
import torch

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lucky import rules  # noqa: E402
from lucky import spec as S  # noqa: E402
from lucky.encode import action_id, batch, encode  # noqa: E402
from lucky.env import Env  # noqa: E402
from lucky.judge import Judge, OnnxNet, TorchNet  # noqa: E402
from lucky.learner import Learner, gae  # noqa: E402
from lucky.mock import MockGame  # noqa: E402
from lucky.net import Net, StageHead, export_onnx, load  # noqa: E402
from lucky.player import TIERS, Player  # noqa: E402
from lucky.sim import Simulator  # noqa: E402
from lucky.types import Action, Item, Observation  # noqa: E402

CKPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "checkpoint")


def rows(n=8):
    rng, out = np.random.default_rng(0), []
    env = Env(MockGame())
    g = 0
    env.reset(20, g)
    while len(out) < n:
        if env.done():
            g += 1
            env.reset(20, g)
        x, legal, ids = env.inputs()
        if len(legal) > 1:
            out.append((x, ids))
        env.step(legal[rng.integers(len(legal))])
    return out


def test_layout():
    assert (S.N_IN, S.N_ACT, S.N_KEY) == (8123, 1076, 849)
    assert isinstance(MockGame(), Simulator)


def test_env_rows():
    for x, ids in rows(200):
        assert x.shape == (S.N_IN,) and np.isfinite(x).all()
        assert all(0 <= i < S.N_ACT for i in ids)
        o, n = S.FEATURES["train_loss_reward"]
        assert not x[o:o + n].any()


def test_gae():
    r, v = np.array([1.0, 0.0, 2.0]), np.array([0.5, 0.2, 0.1])
    assert np.allclose(gae(r, v, 0.0, 1.0) + v, [3.0, 2.0, 2.0])  # lambda 1: the plain return


def test_net_and_learner():
    net = Net(dict(d=32, L=1, heads=4, ff=64))
    R = rows(16)
    X, K, A = (torch.from_numpy(t) for t in batch([x for x, _ in R], [i for _, i in R]))
    lg, v, q, w = net(X, K, A)
    assert lg.shape == q.shape == A.shape and v.shape == w.shape == (16,)
    game = dict(rows=[dict(x=x, ids=np.asarray(i), k=0, logp=-1.0, ver=0, shaped=0.0, win=0.0) for x, i in R], boot=None, win_label=1.0, won=True, fresh=True)
    s = Learner(net).iterate([game], np.random.default_rng(0))
    assert np.isfinite(s["value"]) and s["kept"] == 16


def test_full_rules():
    """the rules that look ahead run on the toy game, and looking ahead does not touch the game itself"""
    rng, judge = np.random.default_rng(1), Judge(Net(dict(d=32, L=1, heads=4, ff=64)))
    cfg = rules.default()
    cfg.seeds, cfg.swap_seeds, cfg.oil_seeds = (2, 4), 1, 2
    hit = 0
    for g in range(4):
        env = Env(MockGame(), cfg, judge=judge)
        env.reset(20, g)
        env.sim.items = [Item(n) for n in ("swapping_device", "oil_can_essence", "credit_card_essence")]
        while not env.done():
            _, legal, _ = env.inputs()
            k = env.refine(legal, int(rng.integers(len(legal))))
            before = repr(env.sim.observe())
            rules.by_value(env, legal, k)
            assert repr(env.sim.observe()) == before
            env.step(legal[k])
            hit += 1
    assert hit > 20


def test_tiers():
    """every tier plays the toy game; the search uses its whole budget and leaves the game alone"""
    net = Net(dict(d=32, L=1, heads=4, ff=64))
    for tier in TIERS:
        player = Player(net, tier)
        if player.search:
            player.search.cfg.sims, player.search.cfg.trees, player.search.cfg.win_max = 40, 2, 1.0
        env = player.env(MockGame())
        env.reset(20, 3)
        for _ in range(12):
            if env.done():
                break
            _, legal, _ = env.inputs()
            if player.search and len(legal) > 1:
                before = repr(env.sim.observe())
                n = player.search.visits(env, legal)
                assert len(n) == len(legal) and 16 <= n.sum() <= 80 and repr(env.sim.observe()) == before
            env.step(player.pick(env)[0])


def test_checkpoint():
    """the weights read back from the ONNX file give the same outputs as the file itself; a second export too"""
    net = load(CKPT + "/policy.onnx")
    R = rows(64)
    B = batch([x for x, _ in R], [i for _, i in R])
    a, b = TorchNet(net)(*B), OnnxNet(CKPT + "/policy.onnx")(*B)
    with tempfile.TemporaryDirectory() as d:
        export_onnx(net, d + "/again.onnx")
        c = OnnxNet(d + "/again.onnx")(*B)
    for x, y, z in zip(a, b, c):
        assert np.allclose(x, y, atol=1e-3) and np.allclose(y, z, atol=1e-4), np.abs(x - y).max()


def test_stage_head():
    """win probability and the 13 stages sum to 1, passed stages are 0, and the other outputs do not change"""
    net = Net(dict(d=32, L=1, heads=4, ff=64))
    R = rows(64)
    B = batch([x for x, _ in R], [i for _, i in R])
    old = TorchNet(net)(*B)
    net.stage = StageHead(32)
    with tempfile.TemporaryDirectory() as d:
        export_onnx(net, d + "/stage.onnx")
        *new, win, death = OnnxNet(d + "/stage.onnx")(*B, outputs=("logits", "value", "q", "win", "win_default", "death_by_stage"))
    assert all(np.allclose(x, y, atol=1e-4) for x, y in zip(old, new))
    assert death.shape == (64, 13) and np.allclose(win + death.sum(1), 1, atol=1e-5)
    o = S.F["rents_paid"]
    paid = B[0][:, o:o + 16].argmax(1)
    assert all((d[:min(p, 12)] == 0).all() for d, p in zip(death, paid))
    with torch.no_grad(), tempfile.TemporaryDirectory() as d:  # extreme values must not become NaN
        net.stage.f2.bias.copy_(torch.linspace(-200, 200, 13))
        export_onnx(net, d + "/stage.onnx")
        win, death = OnnxNet(d + "/stage.onnx")(*B, outputs=("win_default", "death_by_stage"))
    assert np.allclose(win + death.sum(1), 1, atol=1e-5)



def test_checkpoint_probabilities():
    """the shipped file on ordinary and extreme inputs: every output is a finite number, the probabilities are valid and equal to those of torch"""
    names = ("logits", "value", "q", "win", "win_default", "death_by_stage")
    R = rows(24)
    for paid in range(16):  # up to the landlord fight, hopeless, normal and very rich; the first one is all defaults
        for coins in (0, -1000, 10**6):
            o = Observation(floor=20, coins=coins, rent_due=500 * (paid > 0), spins_left=0, rents_paid=paid, rents_total=max(12, paid + 1), spins=9 * paid,
                            boss_fight=paid >= 12, boss_hp=float(coins <= 0), symbols={"coin": 9} if coins > 0 else {})
            R.append((encode(o), [action_id(Action("spin"))]))
    net = load(CKPT + "/policy.onnx").eval()
    with torch.no_grad():
        ref = [t.float().numpy() for t in net(*(torch.from_numpy(x) for x in batch([x for x, _ in R], [i for _, i in R])))]
    for threads, size in ((1, 1), (1, 16), (4, 16)):
        f = OnnxNet(CKPT + "/policy.onnx", threads)
        for i in range(0, len(R), size):
            part = R[i:i + size]
            out = f(*batch([x for x, _ in part], [a for _, a in part]), outputs=names)
            for name, x in zip(names, out):
                assert np.isfinite(x).all(), f"{name} has NaN or infinity"
            win, death = out[4:]
            assert min(win.min(), death.min()) >= 0 and max(win.max(), death.max()) <= 1 + 1e-6
            assert np.abs(win + death.sum(1) - 1).max() < 1e-5
            assert np.abs(win - ref[4][i:i + size]).max() < 1e-4 and np.abs(death - ref[5][i:i + size]).max() < 1e-4


if __name__ == "__main__":
    for k, f in list(globals().items()):
        if k.startswith("test_"):
            f()
            print("ok", k)
