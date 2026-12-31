# Playing the original game

[中文](original-game.zh-CN.md)

How to connect the network to the original game, version 1.2.24, without a simulator. This page is a description only: it explains what an adapter must read and do. **There is no adapter here and no code of the game**; what you may build for your own copy is between you and the game's licence.

The adapter behind our own result works as described here. It was built from [interface.md](interface.md) and won [547 of 576 games](winrate.md#checked-in-the-original-game) on floor 20 (95.0 ± 0.9 %).

- [What you need](#what-you-need)
- [The loop](#the-loop)
- [1. Wait](#1-wait)
- [2. Read](#2-read)
- [3. List the legal actions](#3-list-the-legal-actions)
- [4. Ask the network](#4-ask-the-network)
- [5. Act and confirm](#5-act-and-confirm)
- [The rules without look-ahead](#the-rules-without-look-ahead)
- [A worked example](#a-worked-example)
- [Test it in this order](#test-it-in-this-order)
- [Signs of a fault](#signs-of-a-fault)

## What you need

- **The right version**, 1.2.24, and a profile where floor 20, essences and the landlord fight are unlocked.
- **A way to read the state and to click.** You can do this by hand for a single decision: type the state in, look at the answer, click yourself. For whole games the adapter must see the variables listed in [interface.md](interface.md#where-each-field-is-in-the-original-game). The names there are objects of the running game and their variables, so the simplest place for the reading part is inside the game process of your own copy; it can pass the state to Python over a local connection and receive the action the same way.
- **For a different approach to reading**, see [LandlordAI](https://github.com/Zeno37/LandlordAI) by Zeno37: it reads the game's save and log files and leaves the clicking to the player. We have not checked whether these files hold every field that this network needs.
- **No simulator, and no copy of the running game.** Tier `live` never looks ahead.

| tier | needs a copy of the game | win rate on floor 20 |
|---|---|---|
| **`live`** | no | 95.2 ± 0.15 % in our simulator, 95.0 ± 0.9 % in the original game |
| `default` | yes, hundreds per swap prompt | 96.16 ± 0.03 % in our simulator; 96.6 ± 0.6 % [replayed in the original](winrate.md#checked-in-the-original-game), with the simulator looking ahead |

## The loop

    repeat until the game is won or lost:
        1. wait until the game waits for you
        2. read the observation
        3. list the legal actions
        4. ask the network (tier live)
        5. do what it says on the screen, and check that it happened

In Python your adapter is one class with the methods of [interface.md](interface.md#methods), and `Player` does step 4:

| method | in the original game |
|---|---|
| `reset(floor, seed)` | leave the end screen of the last game if there is one, start a new game on this floor from the title screen, then do step 1: `observe()` is called right after it. The game draws its own random numbers; ignore the seed |
| `observe()`, `legal_actions()`, `outcome()`, `can_use()`, `can_remove()` | read only, steps 2 and 3 |
| `step(action, seed)` | step 5, then step 1. Ignore the seed |
| `clone()` | leave it out |
| `removal_entries()` | instead of `clone()`: the symbols in the removal panel, one name per entry, in the order of the panel |

    python play.py --sim mypackage.myadapter:MyAdapter --tier live --games 1 --show

`play.py` creates a new object of your class for every game. Its constructor takes no arguments and must connect to the game that is already running, not start a second one.

**`removal_entries()`** is needed because the network chooses "remove X" on the main screen, before the panel is open. Either open the panel, read it and close it again (this costs nothing and changes nothing), or build the list from the owned symbols: one entry per group of copies that look the same, that is, with equal type, number text, bonus and multiplier.
It is only called on the main screen when the panel can be opened.

## 1. Wait

One click can start a long chain: reels, payouts, effects, tokens, a new window. Read only when **all** conditions under ["Is the game waiting for the player?"](interface.md#where-each-field-is-in-the-original-game) hold. In words: nothing spins, no effect runs, no number is still counting up, and the open window has stopped moving.

- Check again on the next frame. Two equal readings in a row are safer than one.
- Do not use a fixed delay. A late spin can run many times longer than an early one.
- Set a limit. If the game is not at rest after a long time, save the state and stop, do not click.

## 2. Read

Fill an `Observation` from the [table of fields](interface.md#where-each-field-is-in-the-original-game). The points that go wrong most easily:

- **Coins** are three numbers added up, as long as the display is still counting.
- **Empty cells** are the symbol `empty` or `None`. Both are fine; leaving the cell out is not.
- **Before the first spin** the board already shows the starting symbols.
- **A symbol just taken** is owned (`symbols`) but has no entry in `instances` before the next spin.
- **The landlord's health** is full before the fight, not 0.
- **A wide offer** has no card objects. Its cards are the icons in the text of the window, below the first line.
- **An open inventory** is not a prompt. Report the main screen.

## 3. List the legal actions

List exactly what a player could click now, in this order:

| screen | actions |
|---|---|
| main screen | `spin`; `open_removal` if its button is shown; `toggle_item` once per owned item; `use_item` for every item that can be used up and is switched on |
| any window | `choose` for each entry of `options`: cards from left to right, then the **visible** buttons |
| swap window | also `select_cell` for each cell with a symbol, index = row * 5 + column |
| oil can window | also `select_reel` 0 to 4 |
| removal panel | also `remove` for each symbol entry. The token, the items and `empty` in this panel are no entries |

If `skip` is not on the screen, do not list it: see [forced choices](interface.md#forced-choices). Two equal cards are two entries. `toggle_item` never reaches the network, but the rules need it.

## 4. Ask the network

`Player(net, "live").pick(env)` does it. In another language follow [io.md](io.md): encode the state, build the token list, give one id per legal action and take the highest score. [The legal list](io.md#the-legal-list) has limits, for example at most 3 free actions between two spins.

If only one action is left, take it without asking.

## 5. Act and confirm

| action | what the player does on the screen | it worked if |
|---|---|---|
| `spin` | presses the spin button | the reels turn; later `spins` is one higher, or a window is open in the middle of the spin |
| `choose` a card | clicks the card; in a wide offer its icon in the text | the window closes or the next one opens, and the symbol or item is owned |
| `choose` a button | clicks it once it is active. Buttons can be visible but inactive while the window arrives | the window closes or changes |
| `choose` `reroll_pay` | clicks the reroll button | one token less (or what `reroll_cost` says), new cards |
| `open_removal` | clicks the removal button of the main screen | the panel is open. No token is used yet |
| `remove` | clicks the symbol in the panel | the symbol count and the tokens go down. While tokens are left the panel stays open |
| `select_cell` | clicks the cell on the board | first cell: it is marked and one more is asked for. Second cell: the spin goes on |
| `select_reel` | clicks the reel | the spin goes on |
| `use_item` | clicks the item | the item is gone, often with a new window |
| `toggle_item`, main screen | switches the item off or on, with a right click or its key | `disabled` has changed |
| `toggle_item`, normal symbol offer or rent window | opens the inventory with its button in the window, switches the item there, closes the inventory | `disabled` has changed and the same cards are still offered |

- **If nothing happened, read again and compare before you click a second time.** A second click on a cell takes the first one back, and a second click on a button can hit the next window.
- A switch can be blocked by a fine print, and a wide offer has no inventory button. Then the step changes nothing, which is correct; `Player` notices it and goes on.

## The rules without look-ahead

Tier `live` has only rules that need no trial. In Python they are included. For another language, this is all of them:

| when | what |
|---|---|
| main screen, "remove X" chosen | open the panel, remove X, close the panel if it is still open |
| before a spin, credit card essence on | switch it off, except in the landlord fight |
| main screen or rent window, credit card essence off | switch it on |
| symbol offer with fewer than 20 actions, credit card essence off, reroll possible | switch it on and pay for one reroll. The network sees only the wide offer |
| before a spin, shattered mirror essence on | switch it off |
| just before a symbol is taken, mirror essence off | switch it on. Not for `skip` and rerolls |
| swap window, oil can window | the network answers |

If a switch had no effect, stop switching until the next decision. Between two spins, a credit card essence taken since the last spin has no effect yet: do not use items that open symbol offers. The details are in [rules.md](rules.md#3-credit-card-essence).

## A worked example

All values are invented. The spin is over and the game is at rest. The player owns a credit card essence, which was off for the spin.

    read       prompt "add_tile", options ["cat", "cherry", "cherry", "reroll_pay", "skip"], reroll_tokens 2,
               items [credit_card_essence, disabled]
    list       choose cat, choose cherry, choose cherry, choose reroll_pay, choose skip            5 actions, fewer than 20
    rule       open the inventory, switch the card on, close the inventory      -> check: disabled is false, same cards
               click reroll                                                     -> check: reroll_tokens 1
    wait, read prompt "add_tile_prompt", about 30 options
    list       one choose per card, then reroll_pay and skip
    network    one score per entry; the highest is "cat"
    act        click the icon of the cat in the text                            -> check: symbols has one more cat
    wait, read prompt "", the main screen. The card is on, as it should be here
    network    "spin"
    rule       switch the card off                                              -> check: disabled is true
    act        press spin

## Test it in this order

1. **Read only.** Play some rounds by hand and compare every printed observation with the screen.
2. **Legal list.** At each screen, compare it with what you could click. This finds the expensive mistakes.
3. **One action of each kind**, by command, with the check from the table above.
4. **Whole games** with `--show`. `tests/check_sim.py` and `tests/check_rules.py` need copies of the game, so they cannot test a live adapter.
5. **Count.** Expect about 95 % on floor 20. After 100 games the standard error is still ± 2.2 points, so fewer than about 88 wins mean that something is wrong.

Two quick signs of a fault: the win probability jumps by a lot although nothing happened, or the network keeps choosing actions that change nothing.

## Signs of a fault

| sign | likely cause |
|---|---|
| coins too low right after a spin | read while the coins were still being counted |
| the network never skips, or skips when it must not | buttons read although they are hidden |
| a click does nothing | the button was visible but not active yet |
| the win probability is far off before the first spin | board left empty, or landlord's health 0 |
| the card or the mirror is in the wrong position | the click was lost and nobody checked `disabled` |
| rare missing effects | a debug build of the engine. Use the released one |
| fewer items or symbols on offer than expected | the profile has not unlocked everything |
