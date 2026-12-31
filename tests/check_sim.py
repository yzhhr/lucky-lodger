"""Checks the interface of your simulator with random play (docs/interface.md, "Check your simulator"). It knows nothing about payouts.
python tests/check_sim.py --sim mypackage.mysim:MySimulator --games 20"""
import argparse
import importlib
import os
import random
import sys
from collections import Counter

sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."), os.getcwd()]
from lucky.spec import ITEM_ID, PROMPTS, SYM_ID  # noqa: E402
from lucky.types import Action  # noqa: E402

SEEDS = 1 << 62


def look(s):
    return repr((s.observe(), s.legal_actions(), s.outcome()))


def need(ok, text):
    if not ok:
        sys.exit("FAILED: " + text)


def go(s, x, seed, at):
    try:
        s.step(x, seed)
    except Exception as e:
        raise RuntimeError(f"{at}step refused {x}") from e


def check(make, games, floor):
    steps, prompts, offers, same = 0, set(), 0, 0
    for g in range(games):
        r, a, b = random.Random(g), make(), make()
        a.reset(floor, g)
        b.reset(floor, g)
        while a.outcome() == "running":
            o, legal, now = a.observe(), a.legal_actions(), look(a)
            at = f"game {g}, prompt {o.prompt or 'main screen'}: "
            need(now == look(b), at + "same seeds and actions, but two simulators differ")
            need(legal, at + "empty legal list in a running game")
            need([x.name for x in legal if x.kind == "choose"] == list(o.options), at + f"choose actions and options differ: {legal} / {o.options}")
            need(o.prompt == "" or o.prompt in PROMPTS, at + "unknown prompt type")
            bad = [n for n in o.symbols if n not in SYM_ID] + [i.name for i in o.items if i.name not in ITEM_ID]
            bad += [i.name for i in o.instances if i.name not in SYM_ID]
            need(not bad, at + f"names not in vocab.json: {bad}")
            need(all(n >= 1 for n in o.symbols.values()), at + "an owned symbol with number 0")
            need(all(i.count != 0 for i in o.items), at + "an item with count 0 (an ordinary item has 1)")
            many = Counter(i.name for i in o.instances)
            need(all(n <= o.symbols.get(k, 0) for k, n in many.items()), at + "more instances than owned symbols of a type")
            need(o.boss_max_hp > 0 and (o.boss_fight or o.boss_hp == o.boss_max_hp), at + "boss_hp must be full before the fight")
            need("swap" not in o.prompt or o.swap_left > 0, at + "swap_left is 0 in a swap prompt")
            need("swap" in o.prompt or not o.swap_left and not o.swap_selected, at + "swap_left or swap_selected set outside a swap prompt")
            for x in legal:
                c = a.clone()
                go(c, x, r.randrange(SEEDS), at)
                look(c)
                need(look(a) == now, at + f"stepping a clone with {x} changed the original")
            if o.prompt.startswith("add_tile") or o.prompt in ("rent_due", "rent_increase"):
                for i in o.items:
                    c = a.clone()
                    go(c, Action("toggle_item", i.name), r.randrange(SEEDS), at)
                    need((c.observe().prompt, c.observe().options) == (o.prompt, o.options), at + f"toggle_item {i.name} changed the prompt")
            if any(x.kind == "spin" for x in legal):
                offers += 1
                same += len({look(play(a.clone(), Action("spin"), r.randrange(SEEDS))) for _ in range(8)}) == 1
            x, seed, c = r.choice(legal), r.randrange(SEEDS), a.clone()
            a.step(x, seed)
            need(look(c) == now, at + f"stepping the original with {x} changed its clone")
            b.step(x, seed)
            prompts.add(o.prompt or "main screen")
            steps += 1
        need(not a.legal_actions(), f"game {g}: legal actions after the end")
        need(a.outcome() in ("win", "loss"), f"game {g}: outcome {a.outcome()}")
    need(same < max(offers, 1), "8 clones with 8 seeds always gave the same result of a spin: chance is not taken from the seed")
    print(f"ok: {games} games, {steps} decisions. Prompts seen: {', '.join(sorted(prompts))}")


def play(s, a, seed):
    s.step(a, seed)
    return s


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--sim", default="lucky.mock:MockGame")
    p.add_argument("--games", type=int, default=20)
    p.add_argument("--floor", type=int, default=20)
    a = p.parse_args()
    m, c = a.sim.split(":")
    check(getattr(importlib.import_module(m), c), a.games, a.floor)
