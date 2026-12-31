"""The rules of tier `default`, one small case each, on the toy game (lucky/mock.py). The right answers follow from the toy's invented payouts and a
judge that only looks at coins, so they are worked out here and not recorded. Useful as a specification if you write the rules in another language."""
import os
import sys

import numpy as np

sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."), os.path.dirname(os.path.abspath(__file__))]
from check_rules import Recorder, play  # noqa: E402
from lucky import rules as R  # noqa: E402
from lucky.env import Env  # noqa: E402
from lucky.mock import MockGame, pay  # noqa: E402
from lucky.spec import F, SYMBOLS  # noqa: E402
from lucky.types import Action, Item  # noqa: E402

DENY, SPIN, SKIP = Action("choose", "<icon_deny>"), Action("spin"), Action("choose", "skip")


def toggle(name):
    return Action("toggle_item", name)


class CoinJudge:
    """stands in for the network: a state is worth its coins (sign=1), or the fewer coins the better (sign=-1)"""

    def __init__(self, sign=1):
        self.sign = sign

    def values(self, rows):
        return self.sign * np.array([np.expm1(7 * float(x[F["scalars"]])) for x in rows])

    def best(self, o, legal):
        return legal.index(SKIP)


def start(*items, seed=0, sign=1, cfg=None):
    """a toy game with 100 coins, 12 symbols and these items, before a spin"""
    env = Env(Recorder(MockGame()), cfg or R.default(), judge=CoinJudge(sign))
    env.reset(20, seed)
    g = env.sim.sim
    g.items, g.coins, g.deck = [Item(n) for n in items], 100, [SYMBOLS[(7 * seed + 5 * k) % len(SYMBOLS)] for k in range(12)]
    env.o, env.sim.last = g.observe(), repr((g.observe(), g.legal_actions(), g.outcome()))
    return env


def do(env, a):
    """one decision -> the clicks that reached the game"""
    del env.sim.log[:]
    env.step(a)
    assert not env.sim.errors, env.sim.errors
    return [c for _, c in env.sim.log]


def income(board, reel=None):
    """the toy's payout: double in the middle column, 1 more per symbol in the held reel"""
    return sum(pay(n) * (2 if i % 5 == 2 else 1) + (i % 5 == reel) for i, n in enumerate(board) if n)


def swapped(board, i, j):
    b = list(board)
    b[i], b[j] = b[j], b[i]
    return b


def test_swap():
    """the swap prompt is answered inside the spin, with the best pair; the network sees the offer after it"""
    for rule in (R.default(), R.low()):
        for seed in range(6):
            env = start("swapping_device", seed=seed, cfg=rule)
            clicks = do(env, SPIN)
            board = [n for row in env.sim.log[1][0].board for n in row]
            cells = [i for i, n in enumerate(board) if n]
            best = max(income(swapped(board, i, j)) for i in cells for j in cells)
            assert clicks[0] == SPIN and env.o.prompt == "add_tile"
            assert [c.kind for c in clicks[1:]] == ["select_cell"] * 2 if best > income(board) else clicks[1:] == [DENY]
            assert env.o.coins == 100 + best


def test_swap_declined():
    """no pair is better than no swap: decline, also on a tie"""
    env = start("swapping_device")
    env.sim.sim.deck = [SYMBOLS[0]] * 12  # pays nothing anywhere
    env.sim.last = repr((env.sim.observe(), env.sim.legal_actions(), env.sim.outcome()))
    assert do(env, SPIN) == [SPIN, DENY]


def test_oil_essence():
    """answered inside the spin, with the best reel"""
    for seed in range(6):
        env = start("oil_can_essence", seed=seed)
        clicks = do(env, SPIN)
        board = [n for row in env.sim.log[1][0].board for n in row]
        assert clicks[0] == SPIN and len(clicks) == 2 and clicks[1].kind == "select_reel"
        assert env.o.coins == 100 + max(income(board, r) for r in range(5))


def test_oil_plain():
    """without the essence the network answers, and `refine` may overrule it"""
    env = start("oil_can")
    assert do(env, SPIN) == [SPIN] and env.o.prompt == "oil_can_prompt"
    legal, board = env.legal(), [n for row in env.o.board for n in row]
    k = env.refine(legal, legal.index(DENY))
    assert legal[k].kind == "select_reel" and income(board, legal[k].index) == max(income(board, r) for r in range(5))
    assert env.refine(legal, k) == k  # already the best: stays


def test_swap_then_oil():
    """two prompts in one spin: both are answered, the swap first"""
    kinds = [c.kind for c in do(start("swapping_device", "oil_can_essence"), SPIN)]
    assert kinds == ["spin", "select_cell", "select_cell", "select_reel"]


def test_card():
    """off for the spin; then either on + paid reroll, or on again only at the main screen"""
    on_off, reroll = toggle(R.CARD), Action("choose", "reroll_pay")
    env = start(R.CARD, sign=-1)  # this judge likes to spend the coin of the reroll
    assert do(env, SPIN) == [on_off, SPIN, on_off, reroll]
    assert len(env.legal()) == 22 and not R.item(env.o, R.CARD).disabled  # the network sees the wide offer only
    env = start(R.CARD, sign=1)  # this one does not
    assert do(env, SPIN) == [on_off, SPIN]
    assert len(env.legal()) == 5 and R.item(env.o, R.CARD).disabled
    assert do(env, SKIP) == [SKIP, on_off] and env.o.prompt == ""
    assert do(start(R.CARD, sign=1, cfg=R.low()), SPIN) == [on_off, SPIN, on_off, reroll]  # tier low always pays


def test_mirror():
    """off for the spin and while looking at the offer, on just before a pick, untouched by a skip"""
    env = start(R.MIRROR)
    assert do(env, SPIN) == [toggle(R.MIRROR), SPIN]
    assert do(env, SKIP) == [SKIP]
    assert do(env, SPIN) == [SPIN]
    pick = env.legal()[0]
    assert do(env, pick) == [toggle(R.MIRROR), pick]


def test_removal_macro():
    """'remove X' is one action on the main screen and up to three clicks in the game"""
    env = start()
    legal, x = env.legal(), env.sim.sim.deck[0]
    assert Action("remove", x) in legal and Action("open_removal") not in legal
    assert do(env, Action("remove", x)) == [Action("open_removal"), Action("remove", x)]
    env = start()
    clicks = do(env, SPIN)
    assert clicks == [SPIN] and all(a.kind == "choose" for a in env.legal())  # no removal while an offer is open


class NoCopy:
    """a game that cannot be copied, like a running original"""

    def __init__(self):
        self.sim = MockGame()

    def __getattr__(self, name):
        if name == "clone":
            raise AttributeError(name)
        return getattr(self.sim, name)

    def removal_entries(self):
        c = self.sim.clone()
        c.step(Action("open_removal"), 0)
        return [a.name for a in c.legal_actions() if a.kind == "remove"]


def test_live_needs_no_clone():
    kinds, same = set(), 0
    for seed in range(8):
        a, b = Env(NoCopy(), R.live()), Env(MockGame(), R.live())
        a.reset(20, seed)
        b.reset(20, seed)
        while not a.done():
            legal = a.legal()
            assert legal == b.legal() and not any(x.kind == "toggle_item" for x in legal)
            x = legal[(7 * a.decisions + seed) % len(legal)]
            kinds.add((a.o.prompt, x.kind))
            a.step(x)
            b.step(x)
            assert a.o == b.o
            same += 1
        assert b.done() and a.won() == b.won()
    assert same > 100 and ("", "remove") in kinds and any(p in R.SWAP_PROMPTS for p, _ in kinds), kinds  # the prompts reach the network


def test_everything_at_once():
    """all rules in one spin, in this order"""
    env = start("swapping_device", "oil_can_essence", R.CARD, R.MIRROR, sign=1, cfg=R.low())
    env.cfg.mirror = True
    clicks = do(env, SPIN)
    assert clicks[:3] == [toggle(R.CARD), toggle(R.MIRROR), SPIN]
    assert [c.kind for c in clicks[3:6]] == ["select_cell", "select_cell", "select_reel"]
    assert clicks[6:] == [toggle(R.CARD), Action("choose", "reroll_pay")]
    pick = env.legal()[0]
    assert do(env, pick) == [toggle(R.MIRROR), pick]


class SharedItems(MockGame):
    """a typical mistake: the clone shares its items with the original"""

    def clone(self):
        c = super().clone()
        c.items = self.items
        return c


def test_checker_finds_a_bad_clone():
    class Player:
        def env(self, sim):
            sim.sim.reset(20, 0)
            return Env(sim, R.default(), judge=CoinJudge(-1))

        def pick(self, env):
            return env.legal()[0], None, None

    class Owner:
        def reset(self, floor, seed):
            super().reset(floor, seed)
            self.items = [Item(R.CARD)]

    for base, bad in ((MockGame, False), (SharedItems, True)):
        errors = play(Player(), type("Game", (Owner, base), {})(), 20, 0)[2]
        assert bool(errors) == bad, errors


if __name__ == "__main__":
    for k, f in list(globals().items()):
        if k.startswith("test_"):
            f()
            print("ok", k)
