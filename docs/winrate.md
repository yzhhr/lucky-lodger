# Win rate and its upper bound

[中文](winrate.zh-CN.md)

How the number is counted, what every trick gave, what failed, and how much may be left.

- [How the win rate is counted](#how-the-win-rate-is-counted)
- [Results](#results)
- [Checked in the original game](#checked-in-the-original-game)
- [What the network does not decide in `default`](#what-the-network-does-not-decide-in-default)
- [From zero to 96 %](#from-zero-to-96-)
- [What each trick gave](#what-each-trick-gave)
- [What did not help](#what-did-not-help)
- [A quirk we do not use](#a-quirk-we-do-not-use)
- [The bug](#the-bug)
- [How much is left?](#how-much-is-left)

## How the win rate is counted

> **All look-ahead and all tree search use resampled random numbers, never the real ones of the game being played.**
> Each trial copies the state and gets an independent private seed, so every later board, offer and random effect is drawn anew. The real step uses another seed, which the rules, the search and the network never see.
> The search therefore estimates what happens on average and does not know what will happen. So it cannot use its choices to pick
> a lucky next spin or offer either. Every win rate on this page was measured this way.

**One small exception.** New seeds only change what is drawn later. The cards of a later offer are drawn when it opens, but during the landlord fight the game draws new fine prints at the spin and shows them only after the offer that follows. A copy made at that offer already holds them. The network does not get them as input. In `default` one comparison can be touched: whether to reroll a narrow offer with the credit card essence. Both of its sides see the same fine prints. This comparison and those for the oil cans are together worth +0.05 ± 0.02 points, so the effect should not be larger than that; we did not measure it alone. The rules of `low` never look ahead at an offer. Tree search at an offer has the same flaw.

- **A win** means that all 12 rents are paid and the landlord is beaten, on floor 20, with the rules of game version 1.2.24.
- **The games are played in our own simulator, not in the real game.** We replayed 11,000 whole games of its reference build in the original: all of them are identical at every decision, 412 losses included, with the same seeded random numbers on both sides ([details](training.md#our-simulator)). The win rates come from a faster build with the same rules and its own random numbers. An error in the simulator would also be in these numbers. Cards that the network hardly ever takes are tested much less by this.
- **One known difference, in our favour.** In a wide symbol offer the original does not let the player switch items; our simulator does, and the mirror rule uses it. We did not measure this alone. The whole mirror rule is worth +0.04 points, so the effect should not be larger than that. It occurred in one of the 1,000 replayed `default` games; there our driver made the switch directly, which a player could not do.
- **They were played by our compiled program.** The Python code here made the same choices in every game we compared.
- **Every started game counts.** Games are numbered from 0 without gaps, and a fixed formula turns each number into a seed. There is no saving and loading, and no second try.
- **Greedy play**: always the action with the highest probability. Rules and search may play copies of the state forward, with all random numbers resampled as described above.
- **The games to quote were not used to choose the checkpoint.** 75,000 of the 425,000 were also used to decide that `default` keeps its network-scored rules. Without them its win rate is 96.18 %.
- **±** is one standard error over the games. **Two training runs with equal settings differed by up to 0.34 points ([measured](experiments.md#how-to-read-the-numbers)); this is not included.** So the ± 0.03 of 96.16 % covers the luck of the games only.
- **Differences are paired**: both players got the same games. That makes a difference much more exact than two separate win rates.

425,000 games of `default` = 225,000 paired with `low` + 200,000 recorded for the [strategy guide](strategy.md). They won 96.19 % and 96.14 %.
We decided to pool them after seeing both numbers, because leaving out the lower one would have flattered us.

## Results

| player | win rate | games | difference to `default`, in points |
|---|---|---|---|
| `low`: network + rules that count coins | 96.01 ± 0.03 % | 325,000 | −0.18 ± 0.02 (225,000 shared games) |
| **`default`: the rules ask the network** | **96.16 ± 0.03 %** | 425,000 | |
| `s400`: `default` + tree search when unsure, 8 trees of 400 steps | 96.16 ± 0.11 % | 30,000 | +0.01 ± 0.07 (the same 30,000 games) |
| `s1600`: the same with 1,600 steps per tree | 96.19 ± 0.11 % | 30,000 | +0.04 ± 0.08 (the same 30,000 games) |

On the 30,000 games of the search tiers `default` itself won 96.15 ± 0.11 %. **Any gain from the search is too small to show in these games**: one below about 0.15 points would stay hidden, and a small one is likely. It runs 2.7 times per game and changes about one choice in nine games (`s400`) or one in six (`s1600`).
How the tiers work is explained in [rules.md](rules.md).

### Checked in the original game

There are two checks. They answer different questions.

**1. Replayed: does the simulator agree with the original, up to the last win or loss?** This checks the simulator; it is not a second, independent measurement of the win rate. The rules of `low` and `default` look ahead on copies of the game, which the original cannot make. So the choices were made with the reference build of our simulator, looking ahead with private random numbers as always. Every action was then carried out in the original game.

| player | win rate | games |
|---|---|---|
| **`default`** | **96.6 ± 0.6 % (966 of 1,000)** | 1,000 |
| `low` | 96.2 ± 0.2 % (9,622 of 10,000) | 10,000 |

Consecutive game numbers from 0, none left out; a fixed formula turns each number into a seed. These are the 11,000 games of the [comparison with the simulator](training.md#our-simulator): both sides agreed at every decision and in the result of every game. For this the original drew its random numbers from [one seeded generator](../tests/original_games/README.md#the-seed-does-not-work-in-an-unchanged-game) instead of the clock.

**2. Played directly: does it work without a simulator?** We also let the released network play whole games on floor 20 in the original game itself, run without display, with an adapter built from [interface.md](interface.md). Trying options ahead is slow there, so this used a smaller rule set:
one-step removal, credit card essence (a narrow offer is always rerolled) and mirror timing. This is tier `live`; [Playing the original game](original-game.md) explains how to do it. The network answered the swap and oil can prompts itself.

| where | win rate | games |
|---|---|---|
| original game | 95.0 ± 0.9 % (547 of 576) | 576 |
| our simulator, same rule set | 95.2 ± 0.15 % | 20,000 |

The two agree within the error, but 576 games would not show a difference below about 2 points. This is not the win rate of `default`. Games from the time when the adapter still had faults are not counted. These games ran on the debug build of the engine, which very rarely drops an effect ([details](training.md#our-simulator)).

## What the network does not decide in `default`

Everything else is the network's own choice: which symbol or item to take, skipping, rerolling, when to use an item, what to remove, when to spin. `default` does **no tree search**.
"Trying" means: copy the state, play each option with **resampled** random numbers, look at the result. The random numbers of the real step are never seen.

| what | rule |
|---|---|
| **Credit card essence, switch** | off before a spin (not in the landlord fight), on at the main screen and in the rent prompt |
| **Credit card essence, reroll** | after a spin the offer is narrow, because the card is off. With a reroll token: card on and one paid reroll, unless keeping the narrow offer scores better by more than one standard error. The network then sees only the wide offer |
| **Swapping device and its essence** | answered by the rule alone. Try all pairs of cells that show a symbol (190 at most) and count coins; keep at most 24 candidates; the network scores them; the best 3 must beat "no swap" on fresh random numbers |
| **Oil can essence** | answered by the rule alone. The reel with the most coins, unless the network scores another reel or "no" better by more than one standard error |
| **Oil can** | the network chooses, then the rule checks the choice in the same way |
| **Shattered mirror essence** | off for the spin and while looking at the offer; on just before a symbol is taken; not touched by a skip or a reroll |
| **Removal** | the three clicks are one action, "remove X", on the main screen. Whether and what to remove is the network's choice. Symbols that a fine print protects are not listed |
| **Not offered to the network** | switching items; clicks on items that would do nothing yet; with a credit card essence taken since the last spin, items that open symbol offers; more than 3 free actions, 3 removals or 4 cell selections between two spins |
| **Only one legal action** | played without asking the network |
| **Too long** | a game with more than 1,500 decisions counts as not won |

If a fine print blocks switches, the rules stop switching. A score is the reward on the way to the next decision plus the network's value of the state reached. The details are in [rules.md](rules.md).

## From zero to 96 %

Each line is the network of that moment. The first two blocks were played under old rules of our simulator that still contained [the bug](#the-bug), which made late networks look up to one point too good.

**AlphaZero-style expert iteration** (a plain feed-forward network that learns from its own tree search):

| player | win rate |
|---|---|
| network alone, best generation | about 77 % |
| with 1,600 search steps per move | 80 to 82 % |
| with 6,400 search steps per move | about 82.5 % |

Later generations gained about 0.1 points each, and doubling the search about 0.2. Larger networks, more data and other targets did not break this.
PPO started from that same network reached 90 % after about 3 billion decisions and never got past 93 %.

**PPO from random weights, transformer** (the line that leads to the release):

| decisions, billions | win rate | |
|---|---|---|
| 0.25 | 53.0 % | |
| 0.8 | 79.9 % | past the AlphaZero-style network alone |
| 1.4 | 86.9 % | past that network with search |
| 2.9 | 90.7 % | |
| 4.2 | 92.1 % | |
| 6.0 | 93.0 % | |
| 13.7 | 94.0 % | |
| 26.7 | 94.3 % | 13 billion decisions for 0.3 points |
| 30.0 | 95.1 % | the state of each symbol is an input since 28.6 |
| 34.5 | 95.6 % | removal is one action since 30.1 |
| 36.4 | 95.9 % | the swap rule is in since 34.6 |

Each of these is ± 0.1 to 0.2 % (50,000 games, the last one 75,000).

**After the bug fix, right rules**:

| decisions, billions | step | win rate | gain | compared with |
|---|---|---|---|---|
| 36.4 | the same network, bug fixed | 95.03 ± 0.08 % | | |
| 36.9 | + more training on the right rules | 95.33 ± 0.08 % | +0.30 ± 0.10 | the line above: 0.5 billion fewer decisions |
| 36.9 | + rules for the credit card and oil can essences | 95.58 ± 0.08 % | +0.24 ± 0.03 | the line above: same network, without these rules |
| 41.0 | + training with these rules on | 96.11 ± 0.07 % | +0.53 ± 0.10 | the line above: same rules in play, 4.1 billion fewer decisions |
| | + swap essence answered by the network's value, mirror timing | 96.15 ± 0.07 % | +0.05 ± 0.02 | the line above: same network, without these two |

These 75,000 games are not part of the 425,000. They were also used to choose between versions, so the last lines may be slightly too good. The numbers to quote are those in [Results](#results).

### Were 41 billion decisions necessary?

Probably not. Most of them were spent on plateaus, with inputs that were missing something.

We took the 90 % network from 3.5 billion decisions, gave it the final inputs, and trained it again on the right rules. Three of four runs passed 94 % after 1.2 to 1.6 billion decisions; the fourth stopped at 93.93 % after 1.2 billion. The first time, that step had taken about 10 billion, on easier rules.
So a new run with everything in place might need a few billion. We have not tried this from random weights, and we do not know how long the last two points would take.

**We saw no more gain in this setup.** One further run of 3.8 billion decisions was compared with the released network: +0.16 ± 0.09 on 75,000 games and −0.17 ± 0.07 on 150,000 others, with slightly different rules in play. The two results contradict each other by more than chance alone should allow, about 2.9 standard errors; the different rules may be the reason. The loss comes from one half of the 150,000 games (−0.38 ± 0.10), which we had already used to follow the training and to test rules on the released network; the other half gave +0.05 ± 0.10. The rule for the choice was fixed before: the higher win rate on those 150,000 games. So we kept the earlier network. A second run, with the network-scored rules switched on in training, was 0.26 ± 0.09 and later 0.23 ± 0.09 points below the released network and was stopped early; one run does not show that these rules harm training.

## What each trick gave

**Each line has its own reference, named in the column "compared with".** The lines were measured on different networks at different times, so they cannot be added up.
Every gain is in points of the win rate over all games, both sides played the same 75,000 games under the right rules, and "the N-billion network" is our own network after that many decisions.

Tricks that need training. Both sides are different networks, **with one training run each. Two equal runs differed by up to 0.34 points, so the +0.30 for the removal is only suggestive**:

| trick | gain | compared with | win rates | how sure |
|---|---|---|---|---|
| state of each symbol as input (permanent bonus, multiplier, stored value, times seen), together with fine-print targets | +0.64 ± 0.11 | the same short retraining (about 0.09 billion decisions) of the same 26.7-billion network, without these inputs | 94.46 against 93.83 % | one run each, stopped early. Hiding only the fine-print targets from a trained network changed nothing (−0.01 ± 0.01) |
| removing a symbol as one action instead of three clicks | +0.30 ± 0.11 | the same short retraining, with the three clicks | 94.46 against 94.17 % | one run each, stopped early. Without retraining it gave nothing (−0.01 ± 0.10) |
| training with the credit card and oil can rules switched on | +0.53 ± 0.10 | the 36.9-billion network, with the same rules in play | 96.11 against 95.58 % | contains 4.1 billion more decisions, but training had been flat just before: the last three checkpoints without these rules won 95.18, 95.21 and 95.23 % on one set of games. (The last of them is the 36.9-billion network; on the games of the table above it won 95.33 %.) This fits the rules as the cause, but does not isolate it: there was no equally long run without them |

Rules in play. Both sides are the same network, with and without the rule:

| rule | gain | compared with | win rates | how sure |
|---|---|---|---|---|
| swap devices: scan all pairs, count coins | +0.34 ± 0.03 | the 26.7-billion network answering the swap prompts itself | 93.36 against 93.02 % | this network had never trained with the rule. Later ones, trained with it, lose 0.69 and 0.77 when it is switched off |
| credit card essence: off while spinning, on for offers | +0.13 ± 0.02 | the 36.9-billion network without this rule: it leaves the card on | 95.57 against 95.44 % | fresh games. +0.20 ± 0.02 if the essence is also always taken |
| oil can essence: try all reels, take the one with the most coins | +0.08 ± 0.02 | the 36.9-billion network answering the prompt itself | 95.51 against 95.44 % | fresh games |
| swap essence: the network's value decides | +0.07 ± 0.01 | the 37.2-billion network with the rule that only counts coins | 95.86 against 95.79 % | |
| oil cans and credit card essence: the network's value decides | +0.05 ± 0.02 | the released network, where coins decide for the two essences and the plain oil can is not checked | 96.13 against 96.08 % | fresh games; tested as a set |
| shattered mirror essence: off for the spin, on for the pick | +0.04 ± 0.01 | the released network without this rule: it leaves the mirror on | 96.02 against 95.98 % | uncertain: an earlier network gained 0.04 on one set of games and 0.00 on another |
| all rules of `default` together | +0.18 ± 0.02 | the released network with the rules of `low` | 96.16 against 96.01 % over all games | 225,000 shared games |

**A rule seems to gain more once the policy trains with it.** Our guess is that the policy learns to take the items that the rule uses well. What each rule is worth to the released network is in [experiments.md](experiments.md#what-each-rule-is-worth-now).

## What did not help

Results are in points of the win rate, unless the line says otherwise.

| idea | result | compared with |
|---|---|---|
| larger networks: 2.5, 3.2 and 6.6 million parameters | prediction losses equal within 0.03 % ([scaling](training.md#scaling-experiments)); win rate not measured | the released size, trained on the same data |
| averaging the weights of the last four checkpoints | −0.03 ± 0.11 (50,000 games) | the last checkpoint alone |
| lower learning rate at the end, less entropy | no gain seen; both runs were stopped before the end | the released network, from which they started |
| a random extra penalty for losses, largest at the most dangerous rents | +0.02 ± 0.04 from a 90 % start; +0.03 ± 0.07 from 94.8 % | equal runs without the penalty, two each. The ± covers the games only; an effect below about 0.3 points could hide in the [differences between runs](experiments.md#how-to-read-the-numbers) |
| forcing it to take the swapping device in part of the training games | −0.07 ± 0.08; it then took the item in 17 % of its offers instead of never | the 36.4-billion network, from which it started (old rules, 100,000 games) |
| 68 candidates for more inputs, among them queued offers, recent income and simulated future income | none improved the prediction of the result; win rate not measured | the prediction of the 37.2-billion network alone |
| scoring swaps by win probability instead of value | +0.01 ± 0.01 | the released network scoring them by value |
| choosing when to use an item by the value right after it | −0.35 ± 0.06: the effect shows only after the next spin | the released network choosing by itself |
| never skipping items that seem to have no drawback | +0.04 ± 0.02 on the games used to test it, +0.01 ± 0.02 on fresh ones | tier `low` |
| sparing valuable symbols that a swap would destroy | +0.01 ± 0.02, counted only over the 11,014 games with a swap essence prompt | the swap rule that only counts coins |
| training the network towards the search result | stopped: the expected gain was too small | |

Players' advice, tested as fixed rules on 50,000 paired games each. **All compared with the same network without the rule**: the 13.7-billion network, 93.9 % on these games, not retrained, under the old rules with the bug.

| rule | result in points |
|---|---|
| never take the Hex of Hoarding | −1.04 ± 0.10 (the bug made this item too good) |
| switch Zaroff's Contract off while two or more strong humans are in the deck | −0.39 ± 0.03 |
| never remove below 20 symbols | −0.05 ± 0.07 |
| switch items that destroy symbols off below 20 symbols, item by item | from −0.11 ± 0.03 to +0.03 ± 0.03 |

## A quirk we do not use

`frozen_pizza_essence` gives one extra symbol offer after each spin. If the offer before it was forced by the Hex of Hoarding, the extra one has no `skip` button either. That is only how the screen is drawn: the game itself no longer forces anything.
**Open the inventory and close it again, and `skip` is back.** We tried this in the original game: it worked 179 of 179 times. It does not help in the offer that the hex itself forces (0 of 284).

`default` does not do this. We replayed every one of 200,000 recorded games that it could touch (6,024) with the same network, this time with `skip` in those extra offers. All other games stay as they are.

| | |
|---|---|
| games in which such an offer occurred | about 0.45 % |
| lost before, won now | 30 |
| won before, lost now | 20 |
| **change over all games, compared with `default`** | **+0.005 ± 0.004 points** |

So it may help a little, but we cannot tell it from zero. The network was not trained with it. If you play yourself, use it: it costs nothing.

## The bug

One item, hex_of_hoarding, sometimes forces a pick: "skip" disappears from the next symbol offer. Our simulator still listed "skip". The policy found this out.
It took the hex far too often (45 % of first offers; 22 % after the fix and further training) and simply skipped the drawback.

- The win rate we had measured, 95.9 %, was about 1.0 point too high: the same network lost 0.98 ± 0.06 points when this error and the three below were corrected.
- An audit then compared the list of legal actions with what the game's own screen allows. It found three more errors: the offer of the frozen pizza essence directly after a forced
  one is forced too; empty cells cannot be swapped; the chili powder essence offers 12 peppers, not only "skip".

**A strong policy is the best tester of your rules, and it will not tell you. If one card is picked surprisingly often, check its rules first.**
Compare legal actions, not only payouts. [interface.md](interface.md#forced-choices) lists the cases that are easy to miss.

## How much is left?

3.84 % of the games are still lost. Nobody knows how many of them could be won by a fair player. This is what we know:

**Early picks show no error we can measure.** We took 600 random choices from the first three rents, played the network's choice and up to four alternatives on 512 times each, and tested the best-looking alternative on 512 new continuations. We switched only if the alternative led by more than one standard error, which happened in 59 cases. Averaged over all 600 choices, this changed the win rate by −0.037 ± 0.018 points compared with the network's own choice. The network was an earlier one, at 37.2 billion decisions.
Mistakes of 5 points or more are rarer than about one in 200 early choices. Many tiny errors could still hide: up to about 0.9 points per game would have escaped this test. The same network played on after each choice, so a completely different plan was not tested.

**Search rarely disagrees**, and any gain over `default` without search was too small to show in 30,000 games.

**What we know to be unused or untested:**

| gap | what we know |
|---|---|
| **Items are never switched off by choice.** The network may not switch items in play (this action is masked). Only the rules switch two of them, the credit card essence and the mirror essence. A human can switch any item before every spin | At 94 %, a controller that tried switches on simulated futures changed the win rate by −0.002 ± 0.021 points compared with never switching, and no simple rule helped. In training the network was allowed to switch items, but we saw no gain from it. One side run aimed at it got worse, from −0.06 ± 0.14 to −0.50 ± 0.15 ([details](experiments.md#teaching-it-to-switch-items-off)) |
| The plain credit card can be [held ready for every rent](rules.md#the-plain-credit-card-not-in-the-rules) | at most about 0.03 points for the offers after a rent |
| When to use bombs, booster packs and other clickable items | the network decides alone. Compared with that, a look one decision ahead made it worse (−0.35 ± 0.06); looking two spins ahead gave no clear result (+0.05 ± 0.07) and was stopped |
| Items it hardly ever takes | it may use them badly because it rarely sees them. Forcing one of them in training, the swapping device, did not pay |
| Win estimate after a sudden fall | about 7 points too low in an earlier network, so it may give up good plans too early. Not shown to cost games |
| One network for one floor | trained on floor 20 only |

**Where the losses are:** 72 % at the rents from 300 to 650, 14 % in the landlord fight. In 50,000 games of an earlier network the lost ones looked like this:

| pattern | share of losses |
|---|---|
| in trouble for a long time | 39 % |
| sudden collapse | 22 % |
| up and down | 14 % |
| only at the very end | 13 % |
| slow slide | 12 % |

Our own guess: single tricks are now worth a few hundredths of a point each. A clear step up would need something new, such as a policy that really learns to switch items.
