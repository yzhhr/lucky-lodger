"""How likely is a win from here, and where is the game most likely to end? Only valid for greedy play of the `default` tier on floor 20.

    from lucky.interp import Interp
    r = Interp()(sim.observe())        # r.win, r.death (13 probabilities), r.worst (index into STAGES)

    python -m lucky.interp state.json  # one Observation as JSON: the fields of lucky.types.Observation
"""
import argparse
import json
import sys
import warnings
from collections import namedtuple

from .encode import batch, encode
from .judge import OnnxNet
from .types import Item, Observation, SymbolInstance

STAGES = [f"rent {k}" for k in range(1, 13)] + ["landlord fight"]
Reading = namedtuple("Reading", "win death worst")
NEEDED = ["symbols", "items", "board", "instances", "reroll_tokens", "removal_tokens", "essence_tokens", "prompt", "options", "destroyed_items", "destroyed_symbols"]


def missing(d):
    """fields that a hand-written state does not mention and that can move the numbers. "None of them" has to be written out: [] or 0"""
    out = [k for k in NEEDED if k not in d] + [f"items[{i}].{k}" for i, x in enumerate(d.get("items", [])) for k in ("count", "saved_value") if k not in x]
    return out + [k for k in ("boss_fight", "boss_hp", "boss_max_hp") if k not in d and d.get("rents_paid", 0) >= 12]


class Interp:
    def __init__(self, net="checkpoint/policy.onnx"):
        self.net = OnnxNet(net)
        if "win_default" not in [x.name for x in self.net.s.get_outputs()]:
            raise ValueError(f"{net} has no outputs win_default / death_by_stage; only the released checkpoint has them")

    def __call__(self, o):
        if not any(any(r) for r in o.board):
            warnings.warn("no board given: the numbers can be far off")
        if o.spins > 0 and o.symbols and not o.instances:
            warnings.warn("no symbol instances (times_displayed, permanent bonuses): the numbers can be far off")
        w, d = self.net(*batch([encode(o)], [[0]]), outputs=("win_default", "death_by_stage"))
        return Reading(float(w[0]), d[0], int(d[0].argmax()))


def from_json(d):
    d = dict(d, items=[Item(**x) for x in d.get("items", [])], instances=[SymbolInstance(**x) for x in d.get("instances", [])])
    return Observation(**d)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("state", nargs="?", help="JSON file with one Observation; without it, the first state of the stand-in game (numbers mean nothing there)")
    p.add_argument("--net", default="checkpoint/policy.onnx")
    a = p.parse_args()
    if a.state:
        with open(a.state, encoding="utf-8") as f:
            d = json.load(f)
        if missing(d):
            print("WARNING: not a trustworthy number, these fields are not given: " + ", ".join(missing(d)), file=sys.stderr)
        warnings.simplefilter("ignore")
        o = from_json(d)
    else:
        from .mock import MockGame
        g = MockGame()
        g.reset(20, 0)
        o = g.observe()
        warnings.simplefilter("ignore")
    r = Interp(a.net)(o)
    print(f"P(win) {100 * r.win:.1f} %")
    print(f"most dangerous stage: {STAGES[r.worst]} ({100 * r.death[r.worst]:.1f} %)")
    for s, x in zip(STAGES, r.death):
        if x >= 0.001:
            print(f"  {s:15s}{100 * x:6.1f} %")


if __name__ == "__main__":
    main()
