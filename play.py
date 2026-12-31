"""Plays greedy games with the checkpoint. python play.py --sim mypackage.mysim:MySimulator --games 100 --tier default"""
import argparse
import importlib

import numpy as np

from lucky.player import TIERS, Player


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--sim", default="lucky.mock:MockGame", help="module:Class with the methods of lucky.sim.Simulator")
    p.add_argument("--net", default="checkpoint/policy.onnx", help="ONNX file")
    p.add_argument("--games", type=int, default=10)
    p.add_argument("--seed", type=int, default=0, help="number of the first game")
    p.add_argument("--floor", type=int, default=20)
    p.add_argument("--tier", choices=list(TIERS), default="default", help="live: no look-ahead, needs no clone(); low: coin rules; default: also rules scored with the network; s400 / s1600: also tree search at unsure decisions")
    p.add_argument("--show", action="store_true", help="print every decision")
    a = p.parse_args()
    m, c = a.sim.split(":")
    sim, player, won = getattr(importlib.import_module(m), c), Player(a.net, a.tier), 0
    for g in range(a.seed, a.seed + a.games):
        env = player.env(sim())
        env.reset(a.floor, g)
        while not env.done():
            act, prob, win = player.pick(env)
            if a.show and win is not None:
                print(f"  {env.o.prompt or 'main':24s} {act.kind} {act.name}  p {prob:.2f}  win {win:.3f}")
            env.step(act)
        won += env.won()
        print(f"game {g}: {'won' if env.won() else 'lost'}, {env.decisions} decisions", flush=True)
    r = won / a.games
    print(f"{won} of {a.games} won: {100 * r:.2f} % +- {100 * np.sqrt(r * (1 - r) / a.games):.2f}")
    if player.search:
        print(f"searched {player.search.searched} decisions, changed {player.search.changed}")


if __name__ == "__main__":
    main()
