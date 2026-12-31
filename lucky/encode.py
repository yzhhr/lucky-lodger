"""Observation -> network inputs, Action -> action id. Reference encoder (clear, not fast)."""
import math
from functools import lru_cache

import numpy as np

from .spec import (A, COUNTED, F, FOURIER_SLOTS, FREQS, ITEM_ID, K, N_BASE, N_IN, NB, NC, NI, NP, NR, NS, PROMPT_ID, STATE_K, SYM_ID, button_id)


def slog(x):
    """signed log: sign(x) * ln(1 + |x|)"""
    return math.copysign(math.log1p(abs(x)), x) if x else 0.0


def is_item_prompt(prompt):
    return prompt.startswith(("add_item", "chili_powder"))


def _label(option):
    return option[5:] if option.startswith("icon:") else option


@lru_cache(4096)
def waves(v):
    """sin, cos of one scalar at every frequency"""
    return [f(2 * math.pi * fr * v) for fr in FREQS for f in (math.sin, math.cos)]


def encode(o):
    x = np.zeros(N_IN, np.float32)
    x[F["floor"] + min(max(o.floor, 0), 20)] = 1
    deck = sum(o.symbols.values())
    s = [
        math.log1p(max(o.coins, 0)) / 7,
        min(max(o.coins / o.rent_due, -1), 4) if o.rent_due > 0 else 0,
        math.log1p(max(o.rent_due, 0)) / 7,
        o.spins_left / 10,
        o.rents_paid / 12,
        o.rents_total / 12,
        math.log1p(o.reroll_tokens), math.log1p(o.removal_tokens), math.log1p(o.essence_tokens),
        float(o.boss_fight),
        o.boss_hp / o.boss_max_hp if o.boss_max_hp > 0 else 0,
        o.spins / 150,
        float(o.coins < 0),
        1.0,
        deck / 20,
    ]
    x[F["scalars"]:F["scalars"] + 15] = s  # slot 15 is unused
    x[F["spins_left"] + min(max(int(o.spins_left), 0), 15)] = 1
    x[F["rents_paid"] + min(max(o.rents_paid, 0), 15)] = 1
    for n in o.fine_print:
        x[F["fine_print"] + min(max(n, 0), 47)] += 1
    x[F["prompt"] + PROMPT_ID.get(o.prompt, NP)] = 1  # the last slot = no prompt, or an unknown one
    for name, c in o.symbols.items():
        if name in SYM_ID:
            x[F["symbol_count"] + SYM_ID[name]] = min(c, 12) / 3
            x[F["symbol_present"] + SYM_ID[name]] = 1
    for it in o.items:  # several copies of one item add up
        i = ITEM_ID.get(it.name)
        if i is not None:
            x[F["item_present"] + i] += 1
            x[F["item_disabled"] + i] += it.disabled
            x[F["item_count"] + i] += slog(it.count)
            x[F["item_saved"] + i] += slog(it.saved_value)
    for r, row in enumerate(o.board):
        for c, name in enumerate(row):
            name = name or "empty"  # an empty cell has an input of its own
            if name in SYM_ID:
                x[F["board"] + (r * 5 + c) * NS + SYM_ID[name]] = 1
    for opt in o.options:
        n = _label(opt)
        if n in ITEM_ID and (is_item_prompt(o.prompt) or n not in SYM_ID):
            x[F["offer_item"] + ITEM_ID[n]] += 1
        elif n in SYM_ID:
            x[F["offer_symbol"] + SYM_ID[n]] += 1
        else:
            x[F["button"] + button_id(opt)] += 1
    f32 = np.asarray(s, np.float32)
    for j, slot in enumerate(FOURIER_SLOTS):
        i = F["fourier"] + 2 * j * len(FREQS)
        x[i:i + 2 * len(FREQS)] = waves(float(f32[slot]))
    for c in o.swap_selected:
        x[F["swap_selected"] + c] += 1
    x[F["swap_left"]] = o.swap_left
    # train_loss_reward stays 0: it is used in training only
    _log_counts(x, F["destroyed_item"], [ITEM_ID[n] for n in o.destroyed_items if n in ITEM_ID])
    _log_counts(x, F["destroyed_symbol"], [SYM_ID[n] for n in o.destroyed_symbols if n in SYM_ID])
    x[F["destroyed_symbol_total"]] = math.log1p(len(o.destroyed_symbols))
    _symbol_state(x, o.instances)
    _log_counts(x, F["fine_print_symbol"], [SYM_ID[n] for n in o.fine_print_targets if n in SYM_ID])
    _log_counts(x, F["fine_print_item"], [ITEM_ID[n] for n in o.fine_print_targets if n not in SYM_ID and n in ITEM_ID])
    return x


def _log_counts(x, base, ids):
    for i in set(ids):
        x[base + i] = math.log1p(ids.count(i))


def _symbol_state(x, instances):
    by = {}
    for i in instances:
        if i.name in SYM_ID:
            by.setdefault(SYM_ID[i.name], []).append(i)
    for s, g in by.items():
        shown = [i.times_displayed if i.name in COUNTED else 0 for i in g]
        changed = [i for i, t in zip(g, shown) if i.permanent_bonus or i.permanent_multiplier != 1 or i.saved_value or t]
        if not changed:
            continue
        bonus, mult = [i.permanent_bonus for i in g], [i.permanent_multiplier for i in g]
        v = [math.log1p(len(changed)), slog(sum(bonus)), slog(max(bonus)), slog(max(mult) - 1), slog(min(mult) - 1), slog(sum(i.saved_value for i in g))]
        for lo, hi in ((1, 2), (2, 3), (3, 4), (4, 6), (6, 10), (10, math.inf)):
            v.append(math.log1p(sum(lo <= t < hi for t in shown)))
        x[F["symbol_state"] + s * STATE_K:F["symbol_state"] + (s + 1) * STATE_K] = v


def token_keys(x):
    """keys of the entity tokens present in one encoded row, ascending. Board cells may be listed or left out: the network ignores them."""
    keys = [0, 1]
    for key, feat, n in (("symbol", "symbol_present", NS), ("item", "item_present", NI), ("offer_symbol", "offer_symbol", NS),
                         ("offer_item", "offer_item", NI), ("button", "button", NB)):
        keys += (K[key] + np.flatnonzero(x[F[feat]:F[feat] + n])).tolist()
    return keys + list(range(K["reel"], K["reel"] + NR))


def action_id(a, prompt=""):
    if a.kind == "choose":
        n = _label(a.name)
        if is_item_prompt(prompt):
            order = ((ITEM_ID, "pick_item"), (SYM_ID, "pick_symbol"))
        elif prompt.startswith("add_tile"):
            order = ((SYM_ID, "pick_symbol"), (ITEM_ID, "pick_item"))
        else:
            order = ()
        for ids, block in order:
            if n in ids:
                return A[block] + ids[n]
        return A["button"] + button_id(a.name)
    if a.kind in ("spin", "open_removal"):
        return A[a.kind]
    if a.kind == "remove":
        return A["remove"] + SYM_ID[a.name]
    if a.kind in ("toggle_item", "use_item"):
        return A[a.kind] + ITEM_ID[a.name]
    return A[a.kind] + a.index  # select_cell, select_reel


def batch(rows, legal):
    """rows = encoded inputs, legal = action ids per row -> (dense, token_keys padded with -1, acts padded with the row's first legal id)"""
    keys = [token_keys(x) for x in rows]
    t, w = max(map(len, keys)), max(map(len, legal))
    return (np.stack(rows), np.array([k + [-1] * (t - len(k)) for k in keys], np.int64),
            np.array([list(a) + [a[0]] * (w - len(a)) for a in legal], np.int64))


def softmax(z):
    p = np.exp(z - z.max())
    return p / p.sum()
