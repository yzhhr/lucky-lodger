"""Plays your simulator with tier `default` and checks every click that the rules make (docs/interface.md, "Check your simulator").
python tests/check_rules.py --sim mypackage.mysim:MySimulator --games 5

It needs no reference data: it checks who clicked what and when, not how much a click pays. It shows
- a clone that is not a full copy: looking ahead changed the real game;
- a look-ahead that has seen the seed of the real step;
- the card or the mirror in the wrong position for a spin or a pick;
- a prompt that reaches the network although a rule should have answered it."""
import argparse
import importlib
import os
import sys
from collections import Counter

sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."), os.getcwd()]
from lucky import rules as R  # noqa: E402
from lucky.player import Player  # noqa: E402

CKPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "checkpoint", "policy.onnx")


def look(s):
    return repr((s.observe(), s.legal_actions(), s.outcome()))


def switch(o, name):
    """on | off | None = not owned"""
    i = R.item(o, name)
    return None if i is None else "off" if i.disabled else "on"


class Copy:
    """a clone used to look ahead: remembers the seeds it was given"""

    def __init__(self, sim, tried):
        self.sim, self.tried = sim, tried

    def __getattr__(self, name):
        return getattr(self.sim, name)

    def clone(self):
        return Copy(self.sim.clone(), self.tried)

    def step(self, a, seed):
        self.tried.add(seed)
        self.sim.step(a, seed)


class Recorder:
    """the real game: notes every click, and checks that nothing has changed since the last one"""

    def __init__(self, sim):
        self.sim, self.log, self.errors, self.tried, self.last = sim, [], [], set(), None

    def __getattr__(self, name):
        return getattr(self.sim, name)

    def clone(self):
        return Copy(self.sim.clone(), self.tried)

    def reset(self, floor, seed):
        self.sim.reset(floor, seed)
        self.last = look(self.sim)

    def step(self, a, seed):
        o, now = self.sim.observe(), look(self.sim)
        if now != self.last:
            self.errors.append(f"the game changed while looking ahead, before {a}")
        if seed in self.tried:
            self.errors.append(f"the seed of the real {a} was tried before on a clone")
        self.log.append((o, a))
        self.sim.step(a, seed)
        self.last = look(self.sim)
        if a.kind == "toggle_item" and not R.toggled(self.sim, a.name, switch(o, a.name) == "off"):
            self.log.append((o, "blocked"))


def inspect(prompt, a, clicks):
    """errors in one decision. prompt, a = what the network saw and did; clicks = [(observation before the click, click)]"""
    out, blocked = [], any(c == "blocked" for _, c in clicks)
    if prompt in R.SWAP_PROMPTS:
        out.append("a swap prompt reached the network")
    if a.kind == "toggle_item":
        out.append(f"the network was offered a switch: {a}")
    for o, c in clicks:
        if c == "blocked":
            continue
        card, mirror = switch(o, R.CARD), switch(o, R.MIRROR)
        if c.kind == "spin" and not blocked:
            if card == "on" and not o.boss_fight:
                out.append("a spin with the credit card essence on")
            if mirror == "on":
                out.append("a spin with the mirror essence on")
        if c.kind == "choose" and o.prompt.startswith("add_tile") and c.name not in ("skip", "reroll_pay") and mirror == "off" and not blocked:
            out.append(f"picked {c.name} with the mirror essence off")
        if c.kind == "toggle_item" and c.name not in (R.CARD, R.MIRROR):
            out.append(f"the rules switched {c.name}")
    return out


def names(prompt, a, clicks):
    """what the rules did in one decision, for the summary"""
    n = Counter()
    for o, c in clicks:
        if c == "blocked":
            n["switch click without effect"] += 1
        elif c.kind == "toggle_item":
            n[f"{c.name} {'off' if switch(o, c.name) == 'on' else 'on'}"] += 1
        elif o.prompt in R.SWAP_PROMPTS:
            n["swap declined"] += c.kind == "choose"
            n["swap made"] += c.kind == "select_cell" and len(o.swap_selected) == 1
        elif o.prompt in R.OIL_PROMPTS and prompt not in R.OIL_PROMPTS:
            n["oil can essence: " + ("declined" if c.kind == "choose" else "reel chosen")] += 1
        elif c.name == "reroll_pay" and a.name != "reroll_pay":
            n["paid reroll by the rule"] += 1
        elif c.kind == "open_removal":
            n["removal macro"] += 1
    return n


def play(player, sim, floor, seed):
    """one game -> (env, [(prompt, action of the network, clicks in the real game)], errors)"""
    rec = Recorder(sim)
    env = player.env(rec)
    env.reset(floor, seed)
    out, errors = [], []
    while not env.done():
        o = env.o
        at = f"game {seed}, decision {env.decisions}, prompt {o.prompt or 'main screen'}: "
        a = player.pick(env)[0]
        del rec.log[:]
        env.step(a)
        clicks = list(rec.log)
        errors += [at + e for e in inspect(o.prompt, a, clicks) + rec.errors]
        del rec.errors[:]
        rec.tried.clear()
        out.append((o.prompt, a, clicks))
    return env, out, errors


def check(make, games, floor=20, player=None):
    player, n, decisions = player or Player(CKPT, "default"), Counter(), 0
    for g in range(games):
        _, log, errors = play(player, make(), floor, g)
        if errors:
            sys.exit("FAILED: " + "\n        ".join(errors[:10]))
        decisions += len(log)
        for d in log:
            n += names(*d)
    print(f"ok: {games} games, {decisions} decisions. The rules acted:")
    for k, v in sorted(n.items()):
        print(f"{v:7d}  {k}")
    if n["switch click without effect"]:
        print("A switch click without effect is right only while a fine print blocks the switches.")
    return n


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--sim", default="lucky.mock:MockGame")
    p.add_argument("--games", type=int, default=5)
    p.add_argument("--floor", type=int, default=20)
    a = p.parse_args()
    m, c = a.sim.split(":")
    check(getattr(importlib.import_module(m), c), a.games, a.floor)
