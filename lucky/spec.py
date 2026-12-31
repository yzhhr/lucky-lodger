"""Index layout of the network's inputs and actions. Every number the checkpoint depends on is defined here.

The order of `symbols`, `items`, `prompts` and `buttons` in vocab.json is part of the checkpoint: never sort or edit it.
"""
import json
import os

with open(os.path.join(os.path.dirname(__file__), "vocab.json"), encoding="utf8") as _f:
    VOCAB = json.load(_f)
SYMBOLS, ITEMS, PROMPTS, BUTTONS = (VOCAB[k] for k in ("symbols", "items", "prompts", "buttons"))
SYM_ID = {n: i for i, n in enumerate(SYMBOLS)}
ITEM_ID = {n: i for i, n in enumerate(ITEMS)}
PROMPT_ID = {n: i for i, n in enumerate(PROMPTS)}
NS, NI, NP, NC, NB, NR = len(SYMBOLS), len(ITEMS), len(PROMPTS), 20, 32, 5  # 168 symbols, 227 items, 27 prompts, 20 cells, 32 buttons, 5 reels


def _blocks(spec, start=0):
    out, o = {}, start
    for name, n in spec:
        out[name] = (o, n)
        o += n
    return out, o


VALUE_SCALE = 10.0  # reward units per unit of the network's value

# ---- inputs: name -> (first index, length)
FREQS = (0.25, 0.5, 1.0, 2.0)
FOURIER_SLOTS = (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 14)  # which scalars also get sin / cos features
STATE_K = 12  # attributes per symbol type in `symbol_state`
# the only symbols whose number of appearances is encoded in `symbol_state`; for all others it is ignored
COUNTED = {
    "dud", "turtle", "coal", "crow", "frozen_fossil", "gambler", "golem", "matryoshka_doll_1", "matryoshka_doll_2", "matryoshka_doll_3",
    "matryoshka_doll_4", "present", "rabbit", "robin_hood", "sloth", "snail", "thief", "wine",
}
FEATURES, N_IN = _blocks([
    ("floor", 21), ("scalars", 16), ("spins_left", 16), ("rents_paid", 16), ("fine_print", 48), ("prompt", NP + 1),
    ("symbol_count", NS), ("symbol_present", NS), ("item_present", NI), ("item_disabled", NI), ("item_count", NI), ("item_saved", NI),
    ("board", NC * NS), ("offer_symbol", NS), ("offer_item", NI), ("button", NB), ("fourier", len(FOURIER_SLOTS) * len(FREQS) * 2),
    ("swap_selected", NC), ("swap_left", 1), ("train_loss_reward", 15),
    ("destroyed_item", NI), ("destroyed_symbol", NS), ("destroyed_symbol_total", 1),
    ("symbol_state", NS * STATE_K), ("fine_print_symbol", NS), ("fine_print_item", NI),
])
F = {k: v[0] for k, v in FEATURES.items()}
N_BASE = F["swap_selected"]  # 5,280: the inputs the token keys are derived from
assert (N_BASE, F["destroyed_item"], F["symbol_state"], F["fine_print_symbol"], N_IN) == (5280, 5316, 5712, 7728, 8123)

# ---- actions: name -> (first id, length)
ACTIONS, N_ACT = _blocks([
    ("spin", 1), ("open_removal", 1), ("button", NB), ("pick_symbol", NS), ("pick_item", NI), ("remove", NS),
    ("toggle_item", NI), ("use_item", NI), ("select_cell", NC), ("select_reel", NR),
])
A = {k: v[0] for k, v in ACTIONS.items()}
assert N_ACT == 1076

# ---- entity tokens: key ranges (0 = global token, 1 = prompt token)
KEYS, N_KEY = _blocks([("symbol", NS), ("item", NI), ("cell", NC), ("offer_symbol", NS), ("offer_item", NI), ("button", NB), ("reel", NR)], 2)
K = {k: v[0] for k, v in KEYS.items()}
assert N_KEY == 849


def _fnv1a(b):
    h = 0xCBF29CE484222325
    for x in b:
        h = ((h ^ x) * 0x100000001B3) & (2 ** 64 - 1)
    return h


def button_id(name):
    """0..10 for the known buttons, 24..31 (hash) for every other label; 11..23 are never used"""
    return BUTTONS.index(name) if name in BUTTONS else 24 + _fnv1a(name.encode()) % 8
