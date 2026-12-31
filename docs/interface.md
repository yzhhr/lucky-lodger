# The simulator interface

What your own simulator must offer so that the network, the rules and the training code can use it.

Everything here talks to the game through one class with eight methods: `lucky.sim.Simulator`. A running original game cannot be copied and needs a smaller set: see [original-game.md](original-game.md). This page says what each method must do, what every field means and how every prompt is answered.
It does not say what symbols and items pay or do; that is the game's business and your simulator's. A symbol or item is named here only where the answer to a prompt depends on it.

Names of symbols, items, prompts and buttons are the ones in `lucky/vocab.json`. `lucky/mock.py`, used by the tests, shows the form with invented rules.

- [One game, call by call](#one-game-call-by-call)
- [Methods](#methods)
- [Observation](#observation)
- [Where each field is in the original game](#where-each-field-is-in-the-original-game)
- [Actions](#actions)
- [Prompts](#prompts)
- [Forced choices](#forced-choices)
- [Prompts with several steps](#prompts-with-several-steps)
- [From an observation to an action](#from-an-observation-to-an-action)
- [Check your simulator](#check-your-simulator)

## One game, call by call

    sim.reset(floor=20, seed=...)
    while sim.outcome() == "running":
        o = sim.observe()                 # what the player sees
        legal = sim.legal_actions()       # what the player can do
        a = ...                           # the policy or a rule picks one of them
        sim.step(a, seed=...)             # a new seed for every step
    sim.outcome()                         # "win" or "loss"

Between these calls the rules and the search call `sim.clone()` and play the copies on with their own seeds. The copies are thrown away. The class needs a constructor without arguments.

One `step` runs until the player has something to decide again. A spin therefore includes the board, all payouts and everything automatic, and ends at the next prompt or on the main screen.

## Methods

| method | returns | must hold |
|---|---|---|
| `reset(floor, seed)` | nothing | starts a new game. `floor` is 1 to 20; the checkpoint was trained on 20 only |
| `observe()` | `Observation` | changes nothing. Shows only what a player can see or has seen; never the next offer, the next board or a random number |
| `legal_actions()` | list of `Action` | changes nothing. Same state, same list, same order. Never empty while the game runs, empty when it is over |
| `step(action, seed)` | nothing | `seed` is an integer from 0 to 2^62 - 1. All chance in this step comes from it: same state, action and seed give the same result |
| `clone()` | another simulator | a full, independent copy. Must be cheap: `default` clones hundreds of times at one swap prompt. `copy.deepcopy` is too slow; copy the lists yourself |
| `outcome()` | `"running"`, `"win"`, `"loss"` | `"win"` as soon as the game is won, also if the game itself could go on in endless mode |
| `can_remove(symbol)` | bool | would removing this owned symbol really remove it now? An active fine print can protect it |
| `can_use(item)` | bool | would clicking this item do something now? Some items do nothing until they are charged |

Nothing random should be decided before the step that shows it; a clone would give it away. The original does this once: in the landlord fight, new fine prints are drawn at the spin and shown after the next offer. Best draw them again in every clone; [our simulator did not](winrate.md#how-the-win-rate-is-counted).
`step` also accepts `toggle_item` while a symbol offer (`add_tile`), `rent_due` or `rent_increase` is open, although `legal_actions` does not list it there: the rules for the credit card and mirror essences use it.
The prompt stays open with the same cards. In a wide offer (`add_tile_prompt`) the game hides its inventory button, so nothing can be switched there; the mirror rule still tries. In that case, and if a fine print blocks switching, the step changes nothing.

## Observation

"Default" is used if you leave the field out. A default is not "does not matter": for a trustworthy win prediction give every field (see [win-prediction.md](win-prediction.md#fields-it-needs)). "Without it" says what the network then sees. Fields without a default must be given. The exact scaling is in [io.md](io.md).

| field | meaning | range | default | without it, or if it is wrong |
|---|---|---|---|---|
| `floor` | floor of this game | 1–20 | | |
| `coins` | coins now | can be below 0 | | |
| `rent_due` | coins to pay at the next rent | ≥ 0 | | with 0 the coins-to-rent ratio is 0 |
| `spins_left` | spins before this rent; 0 when it is due | 0–15 | | larger values are cut to 15 in one input |
| `rents_paid` | rents paid in this game, boss fight included | 0–15 | | |
| `rents_total` | 12; in the boss fight always `rents_paid` + 1 | 12–15 | | with 12 in the fight, about one choice in five changes |
| `spins` | spins played in this game | ≥ 0 | | |
| `reroll_tokens`, `removal_tokens`, `essence_tokens` | tokens held | ≥ 0 | 0 | read as "none" |
| `boss_fight` | true while the landlord is fought: from the answer to `boss_fight_2` until the game ends | | false | also decides when the coins for the win bonus are taken |
| `boss_hp`, `boss_max_hp` | health of the landlord. Only the ratio is used | ≥ 0 | 1, 1 | **give it from the start: it is full (ratio 1) before the fight**, not 0. A ratio of 0 looks like a beaten landlord |
| `fine_print` | numbers of the active fine prints, one entry each | 0–47 | none | not seen |
| `prompt` | type of the open prompt, `""` on the main screen | see [Prompts](#prompts) | `""` | an unknown type looks like the main screen, and the rules do not act |
| `options` | everything the open prompt offers, in screen order: cards first, then buttons | names | none | not seen; the offered cards could not be scored |
| `symbols` | owned symbols: name → number, at least 1. Leave out what is no longer owned | | none | not seen. A name with number 0 is read as owned |
| `items` | owned items, see below | | none | not seen |
| `board` | the board shown now, 4 rows of 5 names; `None` or `"empty"` = empty cell. Before the first spin it already shows the starting symbols | | none | a state the network never saw; the win prediction can be far off |
| `swap_selected` | cells already selected in a swap prompt, row * 5 + column | 0–19 | none | hardly changes the network's choice; what can be picked is decided by the legal list |
| `swap_left` | cells still to select | 0–2 | 0 | same |
| `destroyed_items` | names of items destroyed so far, one entry each | | none | not seen |
| `destroyed_symbols` | names of symbols destroyed so far, one entry each. Symbols removed with a token do not count | | none | not seen |
| `instances` | the single owned symbols, see below | | none | read as "all as new" |
| `fine_print_targets` | names that active fine prints speak of, one entry per fine print | | none | not seen |

An unknown name gives no error in an observation: it is left out of the inputs per name but still counts in the totals (number of owned and of destroyed symbols), and an unknown card in
an offer is read as a button. `check_sim.py` reports unknown names.

**Item** (one entry per owned item type)

| field | meaning | default |
|---|---|---|
| `name` | item | |
| `count` | 1 for an ordinary item; more if the entry stands for several copies or shows a charge | **1, not 0** |
| `saved_value` | stored progress or value, 0 if there is none | 0 |
| `disabled` | switched off by the player | false |

**SymbolInstance** (one entry per owned symbol that was there when the last board was drawn. A copy that came later, taken or added, is not listed before the next spin, although `symbols` counts it.
A type may be left out if all its copies are as new)

| field | meaning | default |
|---|---|---|
| `name` | symbol | |
| `permanent_bonus` | coins added for good | 0 |
| `permanent_multiplier` | multiplier for good | 1 |
| `saved_value` | stored value or counter | 0 |
| `times_displayed` | how often this copy has been on the board. Used only for the 18 symbols in `spec.COUNTED`, ignored for all others | 0 |

### Where each field is in the original game

The game's own names in version 1.2.24, for filling an `Observation` from a running game or for comparing your simulator with one. Read them when the game waits for the player, not during an animation.
`Pop-up`, `Reels`, `Items`, `Landlord`, `Coins` and `Coin Sum` are objects of the game; the rest are their variables.

| field | in the game |
|---|---|
| `floor` | `Pop-up`: `current_floor` |
| `coins` | `Coins`: `coins` + `queued_increase`, plus `Coin Sum`: `value` (coins still being counted up on the screen) |
| `rent_due`, `spins_left` | `Pop-up`: first and second entry of `rent_values` |
| `rents_paid`, `rents_total`, `spins` | `Pop-up`: `times_rent_paid`, `times_to_pay_rent`, `spins` |
| `reroll_tokens`, `removal_tokens`, `essence_tokens` | `Pop-up`: same names |
| `boss_fight` | `Pop-up`: `doing_boss_fight` |
| `boss_hp`, `boss_max_hp` | `Landlord`: `hp`, `max_hp` |
| `fine_print`, `fine_print_targets` | `Landlord`: for each entry of `fine_print` its `num`; and its `dynamic_icon`, if it has one |
| `prompt` | `Pop-up`: `type` of the first entry of `emails`; `""` if there is none or it is `inventory` |
| `options`, cards | `add_tile`, `add_item`: the type of each entry of `Pop-up`: `cards`. Wide offers (`..._prompt` types with cards): the `<icon_...>` names in the prompt's text below its first line; `hover_coin` there means `coin` |
| `options`, buttons | after the cards: the first argument of each **visible** entry of `Pop-up`: `buttons` that answers the prompt. In a [forced offer](#forced-choices) `skip` stays in the list but is hidden |
| `symbols` | types of all `icons` of the five reels without `empty`, plus the reels' `icon_types_to_be_added` (taken, but not on a reel before the next spin) |
| `board` | `Reels`: `type` of `displayed_icons`, by row, then column |
| `items` | `Items`: for each entry of `items` its `type`, `item_count`, `saved_value`, `disabled` |
| `swap_selected`, `swap_left` | places of `Reels`: `selected_icons` on the board; `Pop-up`: `symbols_to_select` |
| `destroyed_items` | `Items`: `destroyed_item_types`. The game leaves `lucky_seven` out of this list; add it as often as it is in `destroyed_items` |
| `destroyed_symbols` | `Pop-up`: `destroyed_symbol_types`. Not `removed_symbol_types`: symbols taken out with a removal token are not part of any input |
| `instances` | the same `icons` of the five reels: `type`, `permanent_bonus` (the one for coins, not those for tokens), `permanent_multiplier`, `saved_value`, `times_displayed` |

**Is the game waiting for the player?** Reading too early gives half-finished numbers. All of these must hold:

- no reel is spinning (`Reels`: `spinning`), no effects are running (`effects_playing`, `checking_effects`), and no floating text has an `effect_timer` above 0;
- `Landlord`: `anim_time` is not above 0 and the entrance is over (the hit points count up during it); `HP Sum`: `adding` is false;
- coins and tokens are counted: `value` of `Coin Sum`, the three token values of `Extra Sum` and `queued_increase` of `Coins` are 0;
- if there is a prompt, it has stopped moving (`Pop-up`: `offset_y` equals `offset_top`).

**Use a release build of the engine (version 3.4.4).** The debug build stops a function at some comparisons where the released game goes on, and then a few effects are missing.

**The profile matters.** A new profile has no floor 20, no essences and no landlord fight. All three must be unlocked.

Names of symbols, items, essences, prompts and fine prints are the keys of the game's own data files of these five kinds. `vocab.json` has all 167 symbols and the empty cell (`empty`), all 227 items and essences and all 27 prompt types of this version.

| action | in the game |
|---|---|
| `toggle_item` | each item type once. The game ignores it for `popsicle`, `popsicle_essence` and `frozen_pizza_essence` |
| `use_item` | items with `destroyable` true and not switched off. `can_use` is false for `treasure_map` while `saved_value` is below 20, and for `blue_suits` and `red_suits` below 7 |
| `remove` | the entries of the removal panel. Entries of one type are different if their number text, bonus or multiplier differs. The panel also shows the token itself, the owned items and `empty`; these are no entries. `can_remove` is the symbol's `can_be_removed` |
| `select_cell` | cells whose symbol is not `empty` |

## Actions

`Action(kind, name="", index=-1)`

| kind | name / index | when |
|---|---|---|
| `spin` | | main screen, always. (With 0 coins the original does not spin; we never saw this) |
| `open_removal` | | main screen, with enough removal tokens. The price is `removal_cost` of `Pop-up`, normally 1; a fine print can raise it |
| `toggle_item` | item | main screen: switch it off or on, one entry per owned item |
| `use_item` | item | main screen: click an item that can be used up. List it also when it is not charged yet; `can_use` says whether a click would work |
| `choose` | an entry of `options` | every prompt: take a card or press a button |
| `remove` | symbol | removal panel. One entry per symbol; copies that look different are separate, equal entries |
| `select_cell` | index = row * 5 + column | swap prompt |
| `select_reel` | index = 0–4 | oil can prompt |

The `choose` actions come in the order of `options`, and each carries exactly the text of its entry; other kinds may stand before or after them. In wide offers the name may have the prefix `icon:`; the encoder drops it.
Two equal cards in one offer are two equal entries. The network is only asked if the list has more than one entry; `lucky/env.py` filters it further (see [io.md](io.md#the-legal-list)).

### Buttons

| label | meaning |
|---|---|
| `skip` | take nothing |
| `reroll_pay` | pay for a new symbol offer. The price is `reroll_cost` of `Pop-up`, normally 1 token; a fine print can raise it |
| `pay_reply` | pay the rent |
| `<icon_confirm>` | yes / go on |
| `<icon_deny>` | no / close |
| `<icon_swear_jar>`, `<icon_piggy_bank>`, `<icon_coffee>` | rent prompt: use this item now, before paying |
| `<icon_comfy_pillow>`, `<icon_comfy_pillow_essence>`, `<icon_lucky_seven>` | have an id, but no prompt used them in our games |

Any other label is allowed and gets one of eight shared ids. The rent prompt has one: `<icon_devils_deal>`, use this item instead of paying.

## Prompts

These are the 27 types the network knows. "Can be left" = there is a button that takes nothing.

| type | opens | answers | can be left |
|---|---|---|---|
| `add_tile` | after a spin, after a rent, or from an item: a symbol offer, normally 3 cards | a card, `reroll_pay` with a token, `skip` | yes, except in [forced offers](#forced-choices) |
| `add_tile_prompt` | a wide symbol offer from some items, about 30 cards. The credit cards turn an `add_tile` offer into this type | a card, `reroll_pay` with a token, `skip` | yes, except in [forced offers](#forced-choices) |
| `add_item` | after a rent, or from an item: an item offer, normally 3 cards | a card, `skip` | yes |
| `add_item_prompt` | a wide item offer; did not occur in our checks | a card, `skip` | yes |
| `chili_powder_essence_prompt` | from the item of this name | one of 12 peppers, `skip` | yes |
| `hex_of_emptiness_trigger` | in place of a symbol offer, after this hex has triggered | `skip` | it is the only answer |
| `swap_prompt_1` | during a spin, before the payout, with a swapping device or its essence | two `select_cell`, or `<icon_deny>` | yes |
| `oil_can_prompt` | during a spin, before the payout, with an oil can or its essence | one `select_reel`, or `<icon_deny>` | yes |
| `removal_token_prompt` | after `open_removal`, and again after a removal while tokens are left | `remove`, or `<icon_deny>` | yes |
| `rent_due` | when no spins are left and the rent can be met in some way | `pay_reply` if the coins cover it, and the buttons of the owned items that act here | no |
| `comfy_pillow_prompt`, `comfy_pillow_essence_prompt` | from the item of this name, before a rent | `<icon_confirm>`, `<icon_deny>` | yes |
| `intro` | first thing in a game | `<icon_confirm>` | only answer |
| `rent_increase` | after a rent is paid, and after `boss_fight_2` | `<icon_confirm>` | only answer |
| `comrade_help`, `comrade_help_no_essence`, `init_comrade_help`, `init_comrade_help_no_essence` | after some rents, when tokens are given; the `init` types the first time | `<icon_confirm>` | only answer |
| `fine_print` | when a new fine print becomes active | `<icon_confirm>` | only answer |
| `boss_fight_1`, `boss_fight_2` | after the last ordinary rent, one after the other | `<icon_confirm>` | only answer |
| `communism_intro` | did not occur in our checks | `<icon_confirm>` | only answer |
| `inventory` | not a decision: report the main screen (`""`) instead | | |
| `ending`, `win` | the game is won: `outcome()` is `"win"`, the legal list is empty | none | |
| `game_over`, `out_of_money` | the game is lost: `outcome()` is `"loss"`, the legal list is empty | none | |

The essences of the swapping device and the oil can open the same types as the plain items. Several prompts can follow each other in one spin; each is one more `observe` / `step`.

Only a few types mean something to the code: `add_tile…`, `add_item…` and `chili_powder…` decide whether a card is a symbol or an item, and the rules act at `swap_prompt_1`, `oil_can_prompt`,
`removal_token_prompt`, `rent_due`, `rent_increase` and at symbol offers. A prompt with a single answer may also be skipped by the simulator, but then the network sees fewer states than in training.

## Forced choices

Cases where the legal list is shorter than usual. One choice too many makes every win rate wrong.

| case | legal list |
|---|---|
| `hex_of_hoarding` has triggered | no `skip` in this symbol offer, also after a reroll |
| `frozen_pizza_essence` adds a second offer directly after an offer without `skip` | no `skip` here either, until it is rerolled. In the original it also comes back when the inventory is opened and closed ([a quirk](winrate.md#a-quirk-we-do-not-use)) |
| `frozen_pizza` (the item) adds an offer | with `skip` |
| `hex_of_emptiness` has triggered | only `skip` |
| `chili_powder_essence` | 12 peppers and `skip` |
| swap prompt | only cells with a symbol |
| rent prompt | `pay_reply` only if the coins cover the rent |
| symbol offer | `reroll_pay` only with enough reroll tokens |
| main screen | `open_removal` only with enough removal tokens |

## Prompts with several steps

All values here are invented.

**Swap: two cells.** The first pick keeps the prompt open.

    observe()        prompt "swap_prompt_1", options ["<icon_deny>"], swap_selected [], swap_left 2
    legal_actions()  choose "<icon_deny>", select_cell 0, select_cell 1, select_cell 3, ...      (cell 2 is empty)
    step(Action("select_cell", index=3), seed)
    observe()        prompt "swap_prompt_1", swap_selected [3], swap_left 1
    step(Action("select_cell", index=11), seed)
    observe()        the spin has gone on: the two symbols changed places, coins are paid, and the next prompt is open

Selecting a selected cell again takes it back. `<icon_deny>` at either point ends the prompt without a swap, and the spin goes on.

**Oil can: one reel.**

    observe()        prompt "oil_can_prompt", options ["<icon_deny>"]
    legal_actions()  choose "<icon_deny>", select_reel 0 ... select_reel 4
    step(Action("select_reel", index=2), seed)         # everything that is random now comes from this seed
    observe()        the spin has gone on, or a swap prompt is open

**Removal panel.**

    observe()        prompt "", removal_tokens 2
    step(Action("open_removal"), seed)
    observe()        prompt "removal_token_prompt", options ["<icon_deny>"]
    legal_actions()  choose "<icon_deny>", remove "coin", remove "cherry", ...
    step(Action("remove", "cherry"), seed)
    observe()        prompt "removal_token_prompt", removal_tokens 1     (with no token left: main screen)
    step(Action("choose", "<icon_deny>"), seed)
    observe()        prompt ""

`lucky/env.py` does these three steps as one action on the main screen (the removal macro). A click on `remove` without `can_remove` would waste a token, so such entries are filtered.

**Rent with an item.**

    observe()        prompt "rent_due", coins 40, rent_due 50, options ["<icon_piggy_bank>"]              (no "pay_reply")
    step(Action("choose", "<icon_piggy_bank>"), seed)
    observe()        prompt "rent_due", coins 65, options ["pay_reply"]

## From an observation to an action

`Player` does everything below, with the limits and the rules of its tier. With your class in `mypackage/mysim.py`:

    from lucky.player import Player
    from mypackage.mysim import MySimulator

    player = Player("checkpoint/policy.onnx", tier="default")
    env = player.env(MySimulator())           # wraps the simulator: limits, removal macro, rules
    env.reset(20, 1)                          # floor, seed
    while not env.done():
        action, p, win = player.pick(env)     # p, win = None if there was only one choice
        env.step(action)
    print(env.won())

The bare network, for one state with invented values:

    import numpy as np
    from lucky.encode import action_id, batch, encode
    from lucky.judge import OnnxNet
    from lucky.types import Action, Item, Observation, SymbolInstance

    o = Observation(floor=20, coins=31, rent_due=50, spins_left=3, rents_paid=1, rents_total=12, spins=8, reroll_tokens=1,
                    prompt="add_tile", options=["cat", "cherry", "cherry", "reroll_pay", "skip"],
                    symbols={"coin": 2, "cherry": 1, "cat": 1}, items=[Item("lemon", saved_value=2)],
                    instances=[SymbolInstance("cat", permanent_bonus=1)])           # the coins and the cherry are as new
    legal = [Action("choose", x) for x in o.options]

    row = encode(o)                                                     # 8,123 numbers
    ids = [action_id(a, o.prompt) for a in legal]                       # one id per legal action, equal cards get equal ids
    logits, value, q, win = OnnxNet("checkpoint/policy.onnx")(*batch([row], [ids]))
    k = int(np.argmax(logits[0][:len(legal)]))                          # the k-th logit belongs to the k-th legal action
    print(legal[k], "P(win)", 1 / (1 + np.exp(-win[0])))                # legal[k] goes to sim.step

`batch` makes the three input tensors, among them the token list. In another language, follow [io.md](io.md): it has every index, scaling and action id.

## Check your simulator

Ideally a simulator matches the original game at every decision, random numbers included. In outline: the same seed gives the same game, clones are independent, reading the state changes
nothing, and the legal list is what the game's own screen offers. The interface part of this is a program. It plays at random and sees neither wrong payouts nor every wrong field, so also compare a few
observations with the tables above by hand:

    python tests/check_sim.py --sim mypackage.mysim:MySimulator --games 20

A second program plays with tier `default` and checks every click of the rules. If looking ahead disturbs the real game, or a switch is in the wrong position, it names the game and the decision:

    python tests/check_rules.py --sim mypackage.mysim:MySimulator --games 5

A rule acts only in games that have its item, so look at the counts it prints and play more games if one is missing. [All tests](inference.md#step-by-step).

## Where things are in the code

| | |
|---|---|
| `lucky/sim.py`, `types.py` | this interface as code |
| `lucky/mock.py` | stand-in with invented rules, for the tests |
| `lucky/player.py` | the five tiers |
| `lucky/env.py`, `rules.py`, `judge.py`, `search.py` | reward, legal list with limits, rules, scoring with the network, tree search |
| `lucky/encode.py`, `spec.py`, `net.py` | encoder, index layout, network |
| `lucky/interp.py` | win prediction |
| `lucky/actor.py`, `server.py`, `learner.py` | training |
| `tests/` | checks for your simulator, your encoder and your version of the rules |
