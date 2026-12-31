# Inputs and outputs of the checkpoint

Generated from `lucky/spec.py`. `lucky/encode.py` is the reference encoder: `encode(observation)` gives the input row, `token_keys(row)` the token list,
`action_id(action, prompt)` the action ids. Definitions: ln = natural logarithm, slog(x) = sign(x) ln(1 + |x|). All indices start at 0.

The order of symbols, items, prompts and buttons is the order in `lucky/vocab.json`. It is part of the checkpoint. Do not sort it.
A symbol or item that is not in the list gives no error. It is left out of the blocks per name, but counts in the totals (35 and 5711); an unknown card in an offer is read as a button.

## ONNX file

| tensor | shape | type | meaning |
|---|---|---|---|
| in `dense` | [B, 8123] | float32 | the input row |
| in `token_keys` | [B, T] | int64 | ids of the tokens present, ascending, padded at the end with -1 |
| in `acts` | [B, A] | int64 | ids of the legal actions in the order of your legal list, padded with the first legal id of the row |
| out `logits` | [B, A] | float32 | one per entry of `acts`. Cut the padding, then softmax over the legal entries |
| out `value` | [B] | float32 | expected future reward / 10 |
| out `q` | [B, A] | float32 | the same after taking this action |
| out `win` | [B] | float32 | logit of the probability to win: p = 1 / (1 + exp(-win)) |
| out `win_default` | [B] | float32 | probability to win under greedy play of tier `default`, see [win-prediction.md](win-prediction.md) |
| out `death_by_stage` | [B, 13] | float32 | probability that the game ends at rent 1..12 or in the landlord fight |

`lucky.net.load("checkpoint/policy.onnx")` reads the weights back into PyTorch: each one is stored under its own name. The value head has 68 bins with centres -1.0, -0.91, ..., 5.03 (step 0.09, in units of reward / 10); `value` is
the mean over the bins. Use `win`, not `value`, if you want a probability: `value` also contains rewards for rents and coins.
At the same state a win is worth about 26 reward units more than a loss, so one percentage point of win probability is about 0.026 in `value`.

If the same action stands twice in the legal list (two equal symbols in one offer), pass its id twice; both entries get the same logit. For a greedy choice take the largest logit.

## Input row

| index | block | length | matters | content |
|---|---|---|---|---|
| 0–20 | `floor` | 21 | little | one-hot of the floor (0..20). The checkpoint was trained on floor 20 only. |
| 21–36 | `scalars` | 16 | yes | 16 numbers, see the next table |
| 37–52 | `spins_left` | 16 | yes | one-hot of the spins left before the next rent (0..15) |
| 53–68 | `rents_paid` | 16 | yes | one-hot of the rents paid so far (0..15) |
| 69–116 | `fine_print` | 48 | yes | how many active fine prints have this number (0..47) |
| 117–144 | `prompt` | 28 | yes | one-hot of the open prompt, order `prompts`; the last slot = main screen or an unknown prompt |
| 145–312 | `symbol_count` | 168 | yes | min(owned copies, 12) / 3, per symbol |
| 313–480 | `symbol_present` | 168 | yes | 1 if owned |
| 481–707 | `item_present` | 227 | yes | number of owned entries of this item (normally 0 or 1) |
| 708–934 | `item_disabled` | 227 | little | number of those entries switched off by the player |
| 935–1161 | `item_count` | 227 | yes | sum over the entries of this item of slog(count); the count is 1 for an ordinary item, more for several copies or a charge |
| 1162–1388 | `item_saved` | 227 | yes | sum over the entries of this item of slog(stored progress or value) |
| 1389–4748 | `board` | 3360 | yes | one-hot per cell: index = cell * 168 + symbol, cell = row * 5 + column. The board shown now. An empty cell is the symbol `empty`, not all zeros. Read through the global token; there are no tokens per cell |
| 4749–4916 | `offer_symbol` | 168 | yes | how many times this symbol is among the choices of the open prompt |
| 4917–5143 | `offer_item` | 227 | yes | the same for items (also the peppers of the chili powder essence prompt) |
| 5144–5175 | `button` | 32 | yes | 1 per button present, see Buttons |
| 5176–5279 | `fourier` | 104 | yes | for scalars 0..11 and 14 (in this order) and f in 0.25, 0.5, 1, 2: sin(2 pi f x), cos(2 pi f x). Index = 8 * position + 2 * f index + (0 sin, 1 cos) |
| 5280–5299 | `swap_selected` | 20 | little | 1 for each cell already selected in a swap prompt |
| 5300 | `swap_left` | 1 | little | number of cells still to select (0 outside swap prompts) |
| 5301–5315 | `train_loss_reward` | 15 | yes | training only (the loss penalty that did not help). **Must be 0 in play** |
| 5316–5542 | `destroyed_item` | 227 | yes | ln(1 + how many of this item were destroyed so far) |
| 5543–5710 | `destroyed_symbol` | 168 | yes | ln(1 + how many of this symbol were destroyed so far; removed ones do not count) |
| 5711 | `destroyed_symbol_total` | 1 | little | ln(1 + all destroyed symbols) |
| 5712–7727 | `symbol_state` | 2016 | yes | 12 numbers per symbol type (index = symbol * 12 + k), see below |
| 7728–7895 | `fine_print_symbol` | 168 | yes | ln(1 + number of active fine prints that name this symbol) |
| 7896–8122 | `fine_print_item` | 227 | little | ln(1 + number of active fine prints that name this item) |

"Matters" was measured on about 500 states from our own games. yes: with the block set to 0 (`train_loss_reward`: to 1) the first choice changes in at least 5 % of the states, or `win_default` moves by more than 10 points in some state. little: less than that. `item_disabled` rests on 6 states only, the swap blocks on states made up for the test. Fill in the "little" blocks too.

### Scalars

| index | value |
|---|---|
| 21 | ln(1 + coins) / 7; 0 if coins < 0 |
| 22 | coins / rent due, clipped to -1..4; 0 if no rent is due |
| 23 | ln(1 + rent due) / 7 |
| 24 | spins left / 10 |
| 25 | rents paid / 12 |
| 26 | total rents / 12 |
| 27 | ln(1 + reroll tokens) |
| 28 | ln(1 + removal tokens) |
| 29 | ln(1 + essence tokens) |
| 30 | 1 in the boss fight |
| 31 | boss hp / boss max hp: 1 before the fight, 0 after a win |
| 32 | spins played / 150 |
| 33 | 1 if coins < 0 |
| 34 | constant 1 |
| 35 | number of owned symbols / 20 |
| 36 | unused, leave it 0 |

### Symbol state

Index = 5712 + 12 * symbol + k. All twelve are 0 if every owned instance of the type is as new. If one differs, all instances of the type count.

| k | value |
|---|---|
| 0 | ln(1 + n), n = instances of this type that differ from a new one |
| 1 | slog(sum of permanent bonuses) |
| 2 | slog(largest permanent bonus) |
| 3 | slog(largest permanent multiplier - 1) |
| 4 | slog(smallest permanent multiplier - 1) |
| 5 | slog(sum of saved values) |
| 6 | ln(1 + instances shown 1 times) |
| 7 | ln(1 + instances shown 2 times) |
| 8 | ln(1 + instances shown 3 times) |
| 9 | ln(1 + instances shown 4 to 5 times) |
| 10 | ln(1 + instances shown 6 to 9 times) |
| 11 | ln(1 + instances shown 10 or more times) |

"Shown" counts only for these symbols (`COUNTED` in `spec.py`); for all others it is ignored: `coal`, `crow`, `dud`, `frozen_fossil`, `gambler`, `golem`, `matryoshka_doll_1`, `matryoshka_doll_2`, `matryoshka_doll_3`, `matryoshka_doll_4`, `present`, `rabbit`, `robin_hood`, `sloth`, `snail`, `thief`, `turtle`, `wine`.

## Actions

| id | block | length | meaning |
|---|---|---|---|
| 0 | `spin` | 1 | spin |
| 1 | `open_removal` | 1 | open the removal panel (replaced by the `remove` entries when the removal macro is on) |
| 2–33 | `button` | 32 | press the button with this id |
| 34–201 | `pick_symbol` | 168 | take this symbol from the offer |
| 202–428 | `pick_item` | 227 | take this item from the offer (or this pepper) |
| 429–596 | `remove` | 168 | remove one copy of this symbol. In the panel; with the macro also on the main screen |
| 597–823 | `toggle_item` | 227 | switch the item on or off (masked in evaluation) |
| 824–1050 | `use_item` | 227 | click the item so that it is used up |
| 1051–1070 | `select_cell` | 20 | swap prompt: select cell row * 5 + column |
| 1071–1075 | `select_reel` | 5 | oil can prompt: hold this reel |

### Buttons

| id in block | action id | label |
|---|---|---|
| 0 | 2 | `<icon_confirm>` |
| 1 | 3 | `pay_reply` |
| 2 | 4 | `<icon_deny>` |
| 3 | 5 | `skip` |
| 4 | 6 | `reroll_pay` |
| 5 | 7 | `<icon_swear_jar>` |
| 6 | 8 | `<icon_piggy_bank>` |
| 7 | 9 | `<icon_coffee>` |
| 8 | 10 | `<icon_comfy_pillow>` |
| 9 | 11 | `<icon_comfy_pillow_essence>` |
| 10 | 12 | `<icon_lucky_seven>` |
| 11–23 | | never used |
| 24–31 | 26–33 | every other label: 24 + (64-bit FNV-1a of the label) mod 8 |

### The legal list

The network does not know the rules: it only ranks what you pass. The list must be exactly what a player could do, with the forced choices listed in
[interface.md](interface.md#forced-choices). On top of that, `lucky/env.py` applies the limits the checkpoint was trained with:

- between two spins at most 3 free actions (use an item, open the removal panel), 3 removals and 4 cell selections;
- a game ends after 1,500 decisions and then counts as not won;
- item switches are masked. The rules in `lucky/rules.py` do the useful ones;
- items whose click would do nothing yet are masked;
- with the removal macro, "open the removal panel" on the main screen is replaced by one `remove` entry per symbol that can really be removed.
  Copies of one symbol that look different (another counter or bonus) are separate entries with the same action id. The network scores them equally.

## Token keys

Ascending list of the keys present. Keys 0 (global) and 1 (prompt) are always there.

| key | group | length | present when |
|---|---|---|---|
| 2–169 | `symbol` | 168 | owned symbols |
| 170–396 | `item` | 227 | owned items |
| 397–416 | `cell` | 20 | board cells; accepted and ignored by this checkpoint |
| 417–584 | `offer_symbol` | 168 | offered symbols |
| 585–811 | `offer_item` | 227 | offered items |
| 812–843 | `button` | 32 | buttons |
| 844–848 | `reel` | 5 | reels, always present |

An action is scored from the tokens it points to (for example the offered symbol) and the global token, so a token that is missing from the list gives a wrong score.
Take the list from `token_keys`.
