"""Training loop: actors -> inference server -> learner -> new weights to the server.

    python train.py --iters 20 --actors 4                         # stand-in game of the tests, CPU, a few minutes
    python train.py --sim mypackage.mysim:MySimulator --full ...  # your simulator, sizes of the released run

What --full does not repeat of the released run is listed in docs/training.md ("Run it yourself").
"""
import argparse
import copy
import importlib
import json
import multiprocessing as mp
import os
import time

import numpy as np
import torch

from lucky import rules
from lucky.actor import ActorConfig, play
from lucky.learner import Config, Learner
from lucky.net import Net, export_onnx, load, save
from lucky.player import Player
from lucky.server import Server


def factory(spec):
    m, c = spec.split(":")
    return getattr(importlib.import_module(m), c)


def averaged(learner):
    """a CPU copy of the network with the averaged weights: what is evaluated and saved"""
    net = copy.deepcopy(learner.net).cpu()
    net.load_state_dict(learner.ema)
    return net


def evaluate(net, make, games, first=10**6):
    """greedy games with the rules of tier `low` -> text. The same games every time, none of them used in training"""
    player, won = Player(net, "low"), 0
    for g in range(first, first + games):
        env = player.env(make())
        env.reset(20, g)
        while not env.done():
            env.step(player.pick(env)[0])
        won += env.won()
    r = won / games
    return f"{won} of {games} won: {100 * r:.1f} % +- {100 * (r * (1 - r) / games) ** 0.5:.1f}"


def save_all(learner, out):
    os.makedirs(out, exist_ok=True)
    net = averaged(learner)
    save(net, out + "/policy.pt")
    export_onnx(net, out + "/policy.onnx")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--sim", default="lucky.mock:MockGame", help="module:Class with the methods of lucky.sim.Simulator")
    p.add_argument("--init", default="", help="start from this checkpoint (.onnx or .pt)")
    p.add_argument("--out", default="out")
    p.add_argument("--iters", type=int, default=20)
    p.add_argument("--actors", type=int, default=2)
    p.add_argument("--games", type=int, default=32, help="games side by side per actor")
    p.add_argument("--device", default="cuda" if torch.cuda.is_available() else "cpu")
    p.add_argument("--full", action="store_true", help="network, batch sizes and rules of the released run instead of small ones")
    p.add_argument("--eval", type=int, default=60, help="greedy games before and after training, 0 = none")
    p.add_argument("--save-every", type=int, default=500, help="iterations between two saves")
    p.add_argument("--seed", type=int, default=1)
    a = p.parse_args()
    torch.manual_seed(a.seed)
    if a.device == "cpu":
        torch.set_num_threads(4)
    cfg = Config(shaped_start=0.25 if a.init else 1.0) if a.full else Config(iter_rows=2048, minibatch=512, lr=3e-4, lr_max=1e-3, warmup=20, ema=0.95)
    net = load(a.init) if a.init else Net(None if a.full else dict(d=64, L=2, heads=4, ff=128))
    net.stage = None  # fitted to the released policy; wrong as soon as the policy changes
    learner = Learner(net, cfg, a.device)
    act_rules = rules.RuleConfig(swap_pairs=48) if a.full else rules.low()  # 48 random pairs at a swap prompt instead of all 190
    if a.eval:
        print("before:", evaluate(averaged(learner), factory(a.sim), a.eval), flush=True)
    ctx = mp.get_context("spawn")
    pipes = [ctx.Pipe() for _ in range(a.actors)]
    q = ctx.Queue(maxsize=4096)
    server = Server(copy.deepcopy(net), [s for s, _ in pipes], a.device)
    server.start()
    procs = [ctx.Process(target=play, args=(c, q, factory(a.sim), ActorConfig(games=a.games), a.seed * 1000 + i, act_rules), daemon=True) for i, (_, c) in enumerate(pipes)]
    for x in procs:
        x.start()
    for _, c in pipes:
        c.close()
    rng = np.random.default_rng(a.seed)
    for it in range(a.iters):
        t, games, n = time.time(), [], 0
        while n < cfg.iter_rows:
            games.append(q.get(timeout=600))
            n += len(games[-1]["rows"])
        s = learner.iterate(games, rng)
        server.publish(learner.net.state_dict(), learner.updates)
        if (it + 1) % a.save_every == 0:
            save_all(learner, a.out)
        print(json.dumps(dict(it=it, secs=round(time.time() - t, 1), **{k: round(v, 5) if isinstance(v, float) else v for k, v in s.items()})), flush=True)
    server.stop = True
    for x in procs:
        x.terminate()
    save_all(learner, a.out)
    if a.eval:
        print("after: ", evaluate(averaged(learner), factory(a.sim), a.eval), flush=True)


if __name__ == "__main__":
    main()
