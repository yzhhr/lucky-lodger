"""Environment around a simulator: legal list with limits, removal macro, automatic rules, reward. This is what the policy plays."""
import math

import numpy as np

from . import rules as R
from .encode import action_id, encode
from .types import Action

MAX_FREE, MAX_REMOVE, MAX_SELECT, MAX_DECISIONS = 3, 3, 4, 1500  # free actions / removals / cell selections between two spins; decisions per game
SWAP_COST, OIL_COST = 30, 6  # time of a prompt answered by a coin rule, in steps of the tree search
REMOVAL = "removal_token_prompt"


def reward(prev, action, new, outcome):
    """-> (shaped, win) in reward units. Shaped: +1 per rent paid, small costs for free clicks, and at a loss -0.45 sqrt(missing share of the rent)."""
    shaped = float(max(new.rents_paid - prev.rents_paid, 0))
    if action.kind in ("toggle_item", "use_item", "select_cell"):
        shaped -= 0.05
    elif action.kind == "choose" and prev.prompt == REMOVAL:
        shaped -= 0.2  # opened the removal panel for nothing
    if outcome == "loss" and new.rent_due > 0:
        shaped -= 0.45 * math.sqrt(min(max((new.rent_due - new.coins) / new.rent_due, 0), 1))
    return shaped, 20.0 if outcome == "win" else 0.0


def coin_bonus(coins):
    """added to a win: `coins` = coins right after the last mandatory rent. Keeps a gradient between safe and narrow wins."""
    return 20.0 * min(0.1215 * math.log1p(max(coins, 0)), 1.0)


def streams(seed):
    """-> (chance of the real game, look-ahead of the rules); two streams that never meet"""
    return np.random.default_rng([seed, 0]), Later([seed, 1])


class Later:
    """a random stream that is only set up when it is used: most steps of a search never need their private one"""
    seed = rng = None

    def __init__(self, seed):
        self.seed = seed

    def __getattr__(self, name):
        if name.startswith("__"):
            raise AttributeError(name)
        if self.rng is None:
            self.rng = np.random.default_rng(self.seed)
        return getattr(self.rng, name)


def panel(sim):
    """names in the removal panel, seen by opening it on a clone: one entry per symbol, and per look of a symbol if its copies differ.
    Two copies with different counters are two equal entries of the legal list; the network was trained with such lists.
    A game that cannot be copied offers `removal_entries()` instead and returns the same list."""
    if hasattr(sim, "removal_entries"):
        return sim.removal_entries()
    c = sim.clone()
    c.step(Action("open_removal"), 0)
    return [a.name for a in c.legal_actions() if a.kind == "remove"]


class Env:
    coin_bonus = staticmethod(coin_bonus)

    def __init__(self, sim, cfg=None, allow_toggle=False, judge=None):
        """judge (lucky.judge.Judge) = the network, for rule sets that score options with it"""
        self.sim, self.cfg, self.allow_toggle, self.judge = sim, cfg or R.RuleConfig(), allow_toggle, judge
        self.inner = self.cfg.coins_only()  # the rules inside look-ahead
        if self.cfg.needs_judge() and judge is None:
            raise ValueError("this rule set scores options with the network: pass judge=Judge(net)")

    def reset(self, floor, seed):
        self.rng, self.private = streams(seed)
        self.sim.reset(floor, int(self.rng.integers(1 << 62)))
        self._settle_start()

    def _settle_start(self):
        self.free = self.removes = self.selects = 0
        self.last_toggle, self.panel_paid, self.card_new, self.decisions, self.last_rent_coins = None, False, False, 0, 0.0
        self.o, self.cost = self.sim.observe(), 0

    def fork(self, seed):
        """a copy with a new future: used to restart from interesting states"""
        e = Env.__new__(Env)
        e.__dict__.update(self.__dict__)
        e.sim, e.rng, e.private = self.sim.clone(), np.random.default_rng([seed, 2]), np.random.default_rng([seed, 3])
        return e

    def branch(self, sim, chance=None):
        """a copy for look-ahead, at the state `sim`, with the coin rules and its own (chance, private) streams"""
        e = Env.__new__(Env)
        e.__dict__.update(self.__dict__)
        e.sim, e.cfg, e.cost = sim, self.inner, 0
        e.rng, e.private = chance or (None, None)
        return e

    def trial(self, seed):
        e = self.branch(self.sim.clone(), streams(seed))
        e._settle_start()
        return e

    def reached(self, sim):
        """-> (copy at the state `sim`, reward since the last decision), for look-ahead that steps the simulator itself"""
        e = self.branch(sim)
        e._settle_start()
        return e, reward(self.o, Action("spin"), e.o, sim.outcome())[0]

    def play(self, a):
        """step; -> the reward without the win reward"""
        return self.step(a)[0]

    def click(self, a):
        """an automatic click: no chance involved, so the game's stream is left alone"""
        self.sim.step(a, int(self.private.integers(1 << 62)))

    def chance(self, a):
        self.sim.step(a, int(self.rng.integers(1 << 62)))

    # ---- legal list
    def legal(self):
        if self.done():
            return []
        full = self.sim.legal_actions()
        if len(full) < 2:
            return full
        main = not self.o.prompt
        out = []
        for a in full:
            if a.kind == "select_cell" and self.selects >= MAX_SELECT or a.kind == "remove" and self.removes >= MAX_REMOVE:
                continue
            if a.kind in ("toggle_item", "use_item", "open_removal") and self.free >= MAX_FREE and not (a.kind == "open_removal" and self.panel_paid):
                continue
            if a.kind == "toggle_item" and (not self.allow_toggle or a.name == self.last_toggle or (self.cfg.card and a.name == R.CARD) or (self.cfg.mirror and a.name == R.MIRROR)):
                continue
            if a.kind == "use_item" and (not self.sim.can_use(a.name) or self.cfg.card and self.card_new and a.name in R.OFFER_ITEMS):
                continue
            if a.kind == "open_removal" and self.cfg.removal_macro and main:
                if self.removes < MAX_REMOVE:
                    names = panel(self.sim)
                    ok = {s: self.sim.can_remove(s) for s in dict.fromkeys(names)}
                    out += [Action("remove", s) for s in names if ok[s]]
                continue
            out.append(a)
        return out or full

    # ---- step
    def step(self, a):
        """-> (shaped reward, win reward). Automatic clicks are part of the step: they are no decisions and earn or cost nothing themselves."""
        prev, macro = self.o, self.cfg.removal_macro and not self.o.prompt and a.kind == "remove"
        for t in R.before(prev, a, self.cfg):
            self.click(t)
        if macro:
            self.chance(Action("open_removal"))
            self.chance(a)
            if self.sim.outcome() == "running" and self.sim.observe().prompt == REMOVAL:
                self.chance(R.deny_of(self.sim))
        else:
            self.chance(a)
        new, outcome = self._auto(), self.sim.outcome()
        r = reward(prev, a, new, outcome)
        if new.rents_paid > prev.rents_paid and not new.boss_fight:
            self.last_rent_coins = new.coins
        if outcome == "win":
            r = (r[0], r[1] + coin_bonus(self.last_rent_coins))
        self._count(a, macro)
        self.o, self.decisions = new, self.decisions + 1
        return r

    def _auto(self):
        """play the automatic clicks; -> the state after them"""
        first, o = True, self.sim.observe()
        for _ in range(16):
            clicks = R.after(self, o, first)
            if not clicks:
                break
            if o.prompt in R.SWAP_PROMPTS:
                self.cost, first = self.cost + SWAP_COST * first, False
            self.cost += OIL_COST * (o.prompt in R.OIL_PROMPTS)
            for t in clicks:
                if t.kind == "toggle_item":
                    was = R.item(self.sim.observe(), t.name).disabled
                    self.click(t)
                    if not R.toggled(self.sim, t.name, was):
                        return self.sim.observe()
                else:
                    self.chance(t)
            o = self.sim.observe()
        return o

    def _count(self, a, macro):
        if a.kind == "choose" and a.name == R.CARD:
            self.card_new = True
        if a.kind == "spin":
            self.free = self.removes = self.selects = 0
            self.last_toggle, self.panel_paid, self.card_new = None, False, False
        elif macro:
            self.free += not self.panel_paid
            self.removes, self.panel_paid = self.removes + 1, True
        elif a.kind == "remove":
            self.removes += 1
        elif a.kind == "select_cell":
            self.selects += 1
        elif a.kind in ("toggle_item", "use_item", "open_removal"):
            self.free += 1
            self.last_toggle = a.name if a.kind == "toggle_item" else self.last_toggle

    def done(self):
        return self.sim.outcome() != "running" or self.decisions >= MAX_DECISIONS

    def won(self):
        return self.sim.outcome() == "win"

    def refine(self, legal, k):
        """the rules' second look at the policy's choice `k`; call it before step"""
        return R.refine(self, legal, k)

    def row(self):
        return encode(self.o)

    def inputs(self):
        """-> network input row, legal actions, their ids"""
        legal = self.legal()
        return encode(self.o), legal, [action_id(a, self.o.prompt) for a in legal]
