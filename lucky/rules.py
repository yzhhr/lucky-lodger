"""Rules that act for the player at prompts where looking ahead beats a learned choice. They need the interface only.

- `live()`: nothing looks ahead. For a running game that cannot be copied; needs no `clone()` (see docs/original-game.md).
- `low()`: coins decide. The checkpoint was trained with this set.
- `default()`: the same, but some decisions are scored with the network, and the mirror essence is timed. Slower and stronger.

Look-ahead is fair: every trial runs on a clone with seeds from a private stream, never with the seed the real step will use. All options of
one prompt are tried on the same private seeds, which removes most of the noise from the comparison.
"""
from dataclasses import dataclass, replace

import numpy as np

from .types import Action

SWAP_PROMPTS = ("swap_prompt_1",)
OIL_PROMPTS = ("oil_can_prompt",)
RENT_PROMPTS = ("rent_due", "rent_increase")
CARD, OIL, MIRROR = "credit_card_essence", "oil_can_essence", "shattered_mirror_essence"
# clicking one of these opens symbol offers; not worth it before the first spin with a new card, because the card does not work until then
OFFER_ITEMS = {"symbol_bomb_small", "symbol_bomb_big", "symbol_bomb_very_big", "symbol_bomb_quantum", "booster_pack", "booster_pack_essence", "lunchbox", "adoption_papers"}
WIDE = 20  # an offer with at least this many choices is a wide one


@dataclass
class RuleConfig:
    swap: bool = True            # answer swap prompts
    swap_min_plain: float = 1    # coins only: swapping_device (prompts every spin): swap if the best pair gains at least this many coins
    swap_min_essence: float = 30  # coins only: swapping_device_essence (limited use)
    swap_seeds: int = 2
    swap_pairs: int = 0          # 0 = all 190 pairs; training used 48 random pairs and one seed for the plain device
    card: bool = True            # credit_card_essence: off while spinning, on for the offers
    oil: bool = True             # oil_can_essence: best reel by coins
    oil_seeds: int = 8
    removal_macro: bool = True   # "remove X" is offered directly on the main screen
    mirror: bool = False         # shattered_mirror_essence: off while spinning and looking at an offer, on for the pick itself
    # decisions scored with the network, each with its own switch; these need Env(judge=...)
    swap_value_essence: bool = False  # swapping_device_essence
    swap_value_plain: bool = False    # swapping_device
    oil_value_essence: bool = False   # oil_can_essence
    oil_value_plain: bool = False     # oil can prompt without the essence: second look at the policy's choice
    card_value: bool = False          # credit_card_essence: is the paid reroll worth it?
    seeds: tuple = (8, 32)       # private seeds: for all candidates, then for the finalists
    z: float = 1.0               # oil and card: leave the usual answer only if the gain is above z standard errors
    shortlist: int = 24          # swap: candidates scored with the network, declining included
    shortlist_coins: int = 8     # ... of them the best pairs by coins; the rest are pairs that lead to different decks
    finalists: int = 3           # swap: compared with declining on the second set of seeds

    def needs_judge(self):
        return any(getattr(self, k) for k in VALUE_RULES)

    def coins_only(self):
        """the set that acts inside look-ahead: with network scores in there it would never end"""
        return replace(self, **dict.fromkeys(VALUE_RULES, False))


VALUE_RULES = ("swap_value_essence", "swap_value_plain", "oil_value_essence", "oil_value_plain", "card_value")


def live():
    """the switches that need no trial: swap and oil can prompts go to the network, a narrow offer is always rerolled with the card"""
    return RuleConfig(swap=False, oil=False, mirror=True)


def low():
    return RuleConfig()


def default():
    return RuleConfig(mirror=True, **dict.fromkeys(VALUE_RULES, True))


# ---- helpers
def deny_of(sim):
    return next((a for a in sim.legal_actions() if a.kind == "choose" and "deny" in a.name), None)


def item(o, name):
    return next((i for i in o.items if i.name == name), None)


def draw(rng, n):
    return [int(x) for x in rng.integers(1 << 62, size=n)]


def later_seed(seed, k):
    """private seed for the k-th prompt after the first step of a trial"""
    return int(np.random.SeedSequence([seed, k]).generate_state(1, np.uint64)[0] >> np.uint64(2))


def play_out(sim, actions, seeds):
    """a clone after `actions`; later swap / oil prompts of the same spin are declined"""
    s = sim.clone()
    for a, seed in zip(actions, seeds):
        s.step(a, seed)
    for k in range(6):
        if s.outcome() != "running" or s.observe().prompt not in SWAP_PROMPTS + OIL_PROMPTS:
            break
        d = deny_of(s)
        if d is None:
            break
        s.step(d, later_seed(seeds[-1], k))
    return s


def coins_after(sim, actions, seeds):
    return play_out(sim, actions, seeds).observe().coins


# ---- scoring with the network
def values(env, ends):
    """ends = [(env after a trial, reward so far)] -> reward + value of the state reached; a finished game has its real result"""
    v = np.array([r + (20 + env.coin_bonus(e.o.coins) if e.won() else 0) for e, r in ends], np.float64)
    live = [i for i, (e, _) in enumerate(ends) if not e.done()]
    if live:
        v[live] += env.judge.values([ends[i][0].row() for i in live])
    return v


def compare(env, n, base, trial):
    """-> the better of candidate `base` and its strongest rival among 0..n-1. trial(i, seed) -> (env after the trial, reward)

    All candidates are scored on the first seeds; the best one then has to beat `base` on fresh seeds by more than z standard errors. The second
    set matters: the best of many noisy scores looks better than it is."""
    n1, n2 = env.cfg.seeds

    def score(cands, k):
        seeds = draw(env.private, k)
        return values(env, [trial(i, s) for i in cands for s in seeds]).reshape(len(cands), k)

    m = score(range(n), n1).mean(1)
    best = base
    for i in range(n):
        if m[i] > m[best] + 1e-9:
            best = i
    if best == base:
        return base
    a, b = score([best, base], n2)
    d = a - b
    return best if d.mean() > max(1e-6, env.cfg.z * d.std(ddof=1) / np.sqrt(n2)) else base


# ---- swap devices
def swap_answer(env, first=True):
    """-> the two cell selections to play, or [deny]. `first`: no other swap prompt was answered in this step"""
    sim, cfg, rng = env.sim, env.cfg, env.private
    o, deny = sim.observe(), deny_of(sim)
    if deny is None or o.swap_selected:
        return []
    plain = first and item(o, "swapping_device") is not None
    cells = sorted(a.index for a in sim.legal_actions() if a.kind == "select_cell")
    pairs = [(a, b) for i, a in enumerate(cells) for b in cells[i + 1:]]
    n_seeds = cfg.swap_seeds
    if plain and cfg.swap_pairs and len(pairs) > cfg.swap_pairs:
        pairs, n_seeds = [pairs[i] for i in rng.choice(len(pairs), cfg.swap_pairs, replace=False)], 1
    if not pairs:
        return [deny]
    seeds = draw(rng, n_seeds)
    base = [coins_after(sim, [deny], [s]) for s in seeds]
    gain = [sum(coins_after(sim, clicks(p), [s ^ 0x51, s]) - c for s, c in zip(seeds, base)) / n_seeds for p in pairs]
    if cfg.swap_value_plain if plain else cfg.swap_value_essence:
        best = swap_by_value(env, deny, [pairs[i] for i in sorted(range(len(pairs)), key=lambda i: -gain[i])])
    else:
        i = max(range(len(pairs)), key=lambda i: gain[i])
        best = pairs[i] if gain[i] >= (cfg.swap_min_plain if plain else cfg.swap_min_essence) else None
    return clicks(best) if best else [deny]


def clicks(pair):
    return [Action("select_cell", index=c) for c in pair]


def swap_by_value(env, deny, pairs):
    """pairs, best coins first -> the pair with the highest value, or None to decline"""
    sim, cfg = env.sim, env.cfg
    end = lambda p, s: play_out(sim, clicks(p), [s ^ 0x51, s]) if p else play_out(sim, [deny], [s])
    deck = lambda s: frozenset((k, v) for k, v in s.observe().symbols.items() if v)
    # shortlist: declining, the best pairs by coins, and one pair for every other deck a swap can lead to (a swap can create or destroy symbols)
    seed = draw(env.private, 1)[0]
    seen, short, rest = {deck(end(None, seed))}, [None], []
    for r, p in enumerate(pairs):
        d = deck(end(p, seed))
        if r < cfg.shortlist_coins:
            short.append(p)
        elif d not in seen:
            rest.append(p)
        seen.add(d)
    room = max(cfg.shortlist - len(short), 0)
    short += rest if len(rest) <= room else [rest[k * len(rest) // room] for k in range(room)]

    def score(cands, n):
        seeds = draw(env.private, n)
        return values(env, [env.reached(end(p, s)) for p in cands for s in seeds]).reshape(len(cands), n).mean(1)

    m = score(short, cfg.seeds[0])
    final = [None] + [short[i] for i in sorted(range(1, len(short)), key=lambda i: -m[i])[:cfg.finalists]]
    return final[int(np.argmax(score(final, cfg.seeds[1])))]  # argmax: declining wins a tie


# ---- oil can
def oil_answer(env):
    """oil_can_essence -> [the reel to play] or [deny]"""
    sim, cfg = env.sim, env.cfg
    deny, reels = deny_of(sim), [a for a in sim.legal_actions() if a.kind == "select_reel"]
    if deny is None or not reels:
        return []
    seeds = draw(env.private, cfg.oil_seeds)
    val = lambda a: sum(coins_after(sim, [a], [s]) for s in seeds) / len(seeds)
    v = [(val(a), -i, a) for i, a in enumerate(reels)]
    best = max(v)
    a = best[2] if best[0] >= val(deny) else deny
    if cfg.oil_value_essence:
        cands = [x for x in sim.legal_actions() if x == deny or x.kind == "select_reel"]
        a = cands[by_value(env, cands, cands.index(a))]
    return [a]


def by_value(env, cands, base):
    """one decision, played on to the next one with the coin rules -> index of the action to take"""
    def trial(i, seed):
        t = env.trial(seed)
        return t, t.play(cands[i])

    return compare(env, len(cands), base, trial)


def refine(env, legal, k):
    """second look at the policy's choice `k`: the oil can prompt of the plain item"""
    if env.cfg.oil_value_plain and len(legal) > 1 and env.o.prompt in OIL_PROMPTS:
        return by_value(env, legal, k)
    return k


# ---- credit card
def reroll_pays(env, on, reroll):
    """card on + one paid reroll, or answer the narrow offer as it is? Both are judged after the policy's own pick"""
    def trial(i, seed):
        t = env.trial(seed)
        if i == 0:
            was = item(t.o, CARD).disabled
            t.click(on)
            if toggled(t.sim, CARD, was):
                t.chance(reroll)
            t.o = t.sim.observe()
        r = 0.0
        if not t.done() and t.o.prompt.startswith("add_tile"):
            _, legal, _ = t.inputs()
            if i == 1:
                legal = [a for a in legal if a != reroll] or legal
            r = t.play(legal[env.judge.best(t.o, legal)] if len(legal) > 1 else legal[0])
        return t, r

    return compare(env, 2, 0, trial) == 0


# ---- when the rules act
def before(o, action, cfg):
    """automatic clicks before the policy's action: switch the card (and the mirror) off for the spin, the mirror on for a pick"""
    out = []
    c, m = item(o, CARD), item(o, MIRROR)
    spin = action.kind == "spin"
    pick = o.prompt.startswith("add_tile") and action.kind == "choose" and action.name not in ("skip", "reroll_pay")
    if cfg.card and c and spin and not c.disabled and not o.boss_fight:
        out.append(Action("toggle_item", CARD))
    if cfg.mirror and m and ((spin and not m.disabled) or (pick and m.disabled)):
        out.append(Action("toggle_item", MIRROR))
    return out


def after(env, o, first_swap=True):
    """automatic clicks at a new state, one group at a time; [] = the policy decides. `o` = what the simulator shows now"""
    sim, cfg = env.sim, env.cfg
    if sim.outcome() != "running":
        return []
    if cfg.swap and o.prompt in SWAP_PROMPTS:
        return swap_answer(env, first_swap)
    i = item(o, OIL)
    if cfg.oil and o.prompt in OIL_PROMPTS and i and not i.disabled:
        return oil_answer(env)
    c = item(o, CARD)
    if cfg.card and c and c.disabled:
        on = Action("toggle_item", CARD)
        if not o.prompt or o.prompt in RENT_PROMPTS:
            return [on]
        reroll = Action("choose", "reroll_pay")
        legal = sim.legal_actions()
        if o.prompt.startswith("add_tile") and len(legal) < WIDE and reroll in legal and (not cfg.card_value or reroll_pays(env, on, reroll)):
            return [on, reroll]  # the narrow offer is never shown to the policy
    return []


def toggled(sim, name, before_disabled):
    """a fine print can block every switch; then the rules must stop clicking"""
    i = item(sim.observe(), name)
    return i is not None and i.disabled != before_disabled
