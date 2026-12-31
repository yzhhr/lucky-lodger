# 20 games played in the original game

[中文](README.zh-CN.md)

Seed, actions and coins of 20 whole games of the released network on floor 20 of game version 1.2.24. All numbers were read from the original game while it replayed these actions, not from our simulator. Use them to find the first decision where your simulator differs.

**Which games:** numbers 0 to 7 of tier `low` and of tier `default` in our [comparison with the original](../../docs/training.md#our-simulator), plus the first two lost games of each tier. So 4 of 20 are losses by choice; this is not a win rate.

## The seed does not work in an unchanged game

The original sets its random numbers anew from the clock many times during a game, so **no seed can repeat a game there**. For the comparison we replaced the source of the random numbers and nothing else in the rules:

1. **One generator, seeded once** at the start of the game with `seed`. It is PCG32 (XSH-RR), as built into the engine: multiplier 6364136223846793005, increment 2885390081777926815. Seeding, all modulo 2^64: state = 0; one step; state = state + seed; one step. A step is state = state * multiplier + increment, and a draw is computed from the state before its step. **Check:** seed 1021146053 (`low_0`) gives 3322872652, 4232159238, 3589239034, 2310438081. Setting the seed from the clock does nothing.
2. **A random number from a to b** takes one 32-bit draw r: a + r / 2^32 * (b - a), in 64-bit floating point.
3. **Shuffling a list** goes from the last place i down to 1, swaps place i with place r mod (i + 1), one draw each.
4. **Draws that only affect sound, pictures, texts and shaking** come from a second generator and are not counted.

**The generator runs through the whole game.** For this comparison, ignore the separate `seed` that our interface gives to each `step`.

All other draws happen in the order in which the game makes them, also those whose result it never uses. All unlocks are on: floor 20, essences, the landlord fight.

If your simulator draws its random numbers in another way, the coins will differ. Then only the comparison of rules on equal boards makes sense, not these files.

## Format

One file per game, one JSON object per line. The first line describes the game:

    seed, floor, tier, decisions, result, final_coins, final_spins, final_draws

Then one line per decision, with the state **before** the action:

| field | meaning |
|---|---|
| `i` | number of the decision |
| `prompt` | the open prompt, `""` on the main screen |
| `coins`, `spins`, `rents_paid` | as in [interface.md](../../docs/interface.md#observation) |
| `draws` | random draws made so far. The first line where this differs shows where a rule draws too often or too rarely |
| `action` | `[kind, name, index]` as in [interface.md](../../docs/interface.md#actions) |
| `look` | only for `remove`, and only if the copy looks special: its number, bonus and multiplier in the panel |

**What these files do not test:** no switch of an item (`toggle_item`) occurs in these 20 games, so they say nothing about the credit card and mirror rules.

The actions are single clicks. The removal macro therefore appears as three of them, and the clicks of the rules are included. To replay a game, apply the actions in order and compare `coins` and `draws` before each one.
