# Design choices: what we tried and what we learned

[中文](experiments.zh-CN.md)

The experiments behind the design, including the ones that failed. [winrate.md](winrate.md) has the final results and [training.md](training.md) the final settings.

- [How to read the numbers](#how-to-read-the-numbers)
- [What each rule is worth now](#what-each-rule-is-worth-now)
- [Other floors](#other-floors)
- [Scaling](#scaling)
- [Choosing the settings](#choosing-the-settings)
- [Failures](#failures)
- [What we would do again](#what-we-would-do-again)

## How to read the numbers

- Win rates are for floor 20 with greedy play. Differences are in points of the win rate, ± one standard error, and **paired**: both sides played the same games.
- **"Old rules"** means our simulator before [the bug](winrate.md#the-bug) was fixed. Late networks look up to one point too good there. Comparisons inside one table use the same rules.
- **The standard error covers the luck of the games, not the luck of training.** We measured the second one: four runs of 1.2 billion decisions from one 90 % network, two with a random extra penalty for losses and two without, on the right rules, 75,000 games per point.

| decisions, billions | with penalty, run 1 / run 2 | without, run 1 / run 2 |
|---|---|---|
| 0.1 | 91.8 / 92.1 | 92.1 / 92.1 |
| 0.4 | 93.19 / 92.85 | 93.22 / 92.90 |
| 0.8 | 93.56 / 93.55 | 93.54 / 93.42 |
| 1.2 | 94.03 / 93.76 | 93.93 / 93.73 |

**Two runs with equal settings differed by up to 0.34 points. We saw no effect of the penalty**: the averages of the two sides differ by −0.15 to +0.08 points, less than two equal runs do. With two runs per side, an effect below about 0.3 points would stay hidden. So a gain of 0.3 points from one training run per side is a hint, not a result. Most training comparisons below had one run per side.
Comparisons of rules do not have this problem: both sides are the same network.

## What each rule is worth now

One part of tier `default` is switched off at a time. The network is the released one and is not retrained. All arms use the same games, with the same seeds as recorded `default` games. For a single rule we replayed only the games in which its item appeared; the others cannot change, and we checked this on 400 of them per rule.

| switched off | what happens instead | games replayed | won before → now | change over all 100,000 games |
|---|---|---|---|---|
| swap rule (device and essence) | the network answers the swap prompts | 18,791 | 18,702 → 17,835 | **−0.87 ± 0.03** |
| credit card essence rule | the card stays on, no automatic reroll | 14,905 | 14,782 → 14,537 | **−0.25 ± 0.02** |
| oil can rules (can and essence) | the network answers the oil can prompts | 16,640 | 16,393 → 16,292 | **−0.10 ± 0.02** |
| mirror essence rule | the mirror stays on | 1,546 | 1,440 → 1,412 | −0.03 ± 0.01 |
| **all four** | removal stays one action | 43,425 | 42,900 → 41,601 | **−1.30 ± 0.04** |

`default` won 96.19 % of these 100,000 games, and **the network without the four item rules 94.89 ± 0.07 %**. So the network does most of the work, and the swap rule is by far the most useful of the rules. The control games did not change once (2,000 replayed, 0 different results).
Games in which these items appear are won more often than others because long games see more items, so compare only within a line.

This tells what the finished player loses without a part. It does not tell what a network trained without that part would reach: this one learned to pick the items that its rules use well.

## Other floors

The network was trained on floor 20 only. Tier `low` on some other floors, right rules:

| floor | win rate | games |
|---|---|---|
| 5 | 99.91 ± 0.03 % | 10,000 |
| 10 | 99.66 ± 0.06 % | 10,000 |
| 15 | 99.42 ± 0.08 % | 10,000 |
| 16 | 97.80 ± 0.10 % | 20,000 |
| 17 | 97.73 ± 0.11 % | 20,000 |
| 18 | 97.45 ± 0.11 % | 20,000 |
| 19 | 95.93 ± 0.14 % | 20,000 |
| 20 | 96.01 ± 0.03 % | 325,000 |

Floors 5 to 18 are easier for it, although it never saw them; 19 is as hard as 20 within the error. Nobody has trained or tuned anything for them here.

## Scaling

### Decisions

From random weights, the transformer needed about 3 billion decisions for 90 %, 6 for 93 % and 14 for 94 % (old rules, [curve](winrate.md#from-zero-to-96-)). In a plain feed-forward network trained with PPO, each doubling of the decisions gave +0.61 ± 0.12 points after the first 3 billion, and +0.27 ± 0.18 after the first 6 billion.
Every later jump came from a change of inputs, interface or rules, not from more decisions alone.

### Network type

Same algorithm, old rules, 50,000 games per point:

| decisions, billions | feed-forward, 5.5 M parameters, started from the AlphaZero-style network (about 77 %) | transformer, 1.55 M parameters, started from random weights |
|---|---|---|
| about 0.1 / 0.4 | 81.1 (0.11) | 68.5 (0.44) |
| about 3 | 89.7 | 90.7 |
| about 5.5 | 91.3 | 93.0 |
| about 8.5 | 91.7 | 93.5 |
| about 11 | 91.9 | 93.9 |
| about 15.6 | 92.3 | 94.2 |
| 26.5 | 92.7 | 94.3 |

**The smaller transformer passed the larger feed-forward network after about 3 billion decisions, without its head start.** The start and the input format differ too, so this is not a clean test of attention. Trained on the same labels, the transformer also predicted better (loss 0.151 against 0.165).

### Network size

| test | result |
|---|---|
| feed-forward, 20.5 M instead of 5.5 M parameters, trained to imitate the 92 % network | +0.05 ± 0.12 against the network it imitates. The same training at the old size gave +0.18 ± 0.13 |
| PPO continued with a feed-forward network of about 20 M parameters | from 91.4 to 92.2 %; 0.4 to 1.2 points (± 0.16) behind the smaller line at every checkpoint, stopped |
| transformers with 2.5, 3.2 and 6.6 M parameters | the same prediction losses within 0.03 % ([table](training.md#scaling-experiments)); win rate not measured |

We found no sign that size was the limit. None of the larger networks was trained from random weights.

### Search

Search was worth a lot for a weak network. For a strong one any gain was too small to show in 30,000 games. (The AlphaZero-style network here is an earlier generation than the best one in [winrate.md](winrate.md#from-zero-to-96-).)

| network | search steps per move | win rate or gain |
|---|---|---|
| AlphaZero-style, 76.2 % alone (old rules) | 1,600 | 80.8 ± 0.6 % |
| | 6,400 | 81.1 ± 0.7 % |
| | 25,600 | 81.6 ± 1.2 %: no clear gain for 16 times the search |
| PPO, 91.9 % alone (old rules) | 400 | +0.73 ± 0.48 |
| released, `default` | 400 / 1,600, only when unsure | +0.01 ± 0.07 / +0.04 ± 0.08 |

Forcing the search to try unlikely actions did not help either (−0.58 ± 0.50 and −0.15 ± 0.47 against the plain search, on the PPO network).

**Where you search matters more than how much.** On an earlier 94 % network, searching only at special prompts such as cell and reel selections gave +0.54 ± 0.06 at 3.6 % of the cost of searching everywhere. This pointed us to the real problem: the [swap prompt](#the-policy-could-not-see-its-own-selection).

## Choosing the settings

| choice | what we compared | result | what we did |
|---|---|---|---|
| state of each symbol as input | hidden from networks trained with it, right rules | −0.28 ± 0.10 and −0.38 ± 0.09 | kept |
| removal as one action | switched off in the network trained with it, right rules | −0.30 ± 0.09 | kept |
| fine-print targets as input | hidden | −0.01 ± 0.01 | kept, but useless so far |
| destroyed items as input | hidden, two networks | +0.08 ± 0.08 and −0.06 ± 0.07 | kept, no effect seen |
| peak learning rate | 1.5e-4, 4.5e-4 and 1.35e-3, short supervised runs | 4.5e-4 was best, except for the widest network (1.5e-4); 1.35e-3 was worse for all | used for the size comparison only |
| learning rate decay and less entropy at the end | two runs from the released network | +0.09 ± 0.09, then −0.14 ± 0.09; the other −0.04 ± 0.09 | dropped |
| bonus for leftover coins | network trained with it against its start, old rules, 100,000 games | win rate +0.16 ± 0.10; median coins in won games from about 1,240 to 1,730 | kept: it does not cost wins |
| averaging the policy over shuffled boards | 4 and 8 shuffles | −0.02 ± 0.07 and −0.07 ± 0.08 | dropped |
| 32-bit, 16-bit or 8-bit inference | same 94 % network, old rules, 50,000 games | fp16 −0.02 ± 0.02, bf16 −0.01 ± 0.05, **int8 −0.73 ± 0.21** | 16 bit is safe, plain int8 is not |

### When to stop a game early

Most games are decided long before they end. Stopping at a high win probability saves simulation but hides some losses from the learner. Measured on full games (old rules):

| stop at win probability | games stopped | of these, really lost | share of all losses hidden | decisions saved |
|---|---|---|---|---|
| 0.99 | 94.8 % | 0.69 % | 11.3 % | 77 % |
| 0.995 | | 0.35 % | 5.7 % | 73 % |
| 0.999 | | 0.04 % | 0.7 % | 63 % |
| **0.99, but one game in ten is played out** | | | 10.2 % | 69 % |

We used the last line. The games that are played out keep the win head honest, because their labels are real results.

## Failures

### A policy found the bug in our rules

A missing "forced choice" made one item too good, and the network took it in 45 % of first offers. Measured win rate 95.9 %, real 95.0 %. On the same games, correcting the rules cost the network 0.98 ± 0.06 points: 0.94 ± 0.06 from this one error, the rest from three smaller ones. [The story](winrate.md#the-bug)

### The policy could not see its own selection

The swap prompt needs two clicks, one for each cell. The first cell was **not part of the input**. So the state after the first click looked the same as before, the greedy policy clicked the same cell again, and that took the selection back.
In 1,743 swap prompts it never completed a single swap. The win rate showed nothing unusual; we found it by searching prompt by prompt.

| fix, on an earlier network under old rules | gain |
|---|---|
| never click the selected cell again | +0.22 ± 0.04 |
| search at the swap prompts only | +0.43 ± 0.07 |

In games with a swapping device the search raised the win rate from 76.9 to 93.2 %. Later we added the selection to the input, but the pairs that the network chose were still no better than random: median rank 96 of 190 by coins. The effect of a pair depends on neighbours, and
[board cells are not tokens](training.md#network) in this network. So a rule tries all pairs now.

**Lesson: count how often each action is completed, not only how often you win.**

### One NaN destroyed everything at once

After 1.9 billion decisions a single non-finite gradient went through gradient clipping, which spread it to every weight. From there it reached the averaged weights, the optimiser state and the only checkpoint.
Since then: skip an update whose gradient norm is not finite, clamp the log-ratio, keep several checkpoints, check the weights before saving.

The skipping then hid a second fault. At one point 6.1 % of all updates were skipped. The entropy term took `exp` of the scores of **illegal** actions before masking them. These scores get no gradient, so they drift; above 88.7 `exp` overflows in 32 bits, and infinity times zero is NaN.
Masking before `exp` brought the skipped updates from 6.1 % to 0 of 29,060, and all other results stayed the same bit by bit.

**Lesson: a safety net needs a counter that somebody reads.**

### Tuning by a diagnostic instead of by the win rate

In the feed-forward line the KL divergence per iteration was 30 times below its target and the learning rate sat at its upper limit. That looked like wasted potential. We raised the limit from 2.1e-4 to 4e-4, took two passes over the data instead of one and lowered lambda from 0.99 to 0.95, all at once.
The win rate fell from about 92.6 to 91.7 % and was still at 92.1 % after 6 billion more decisions. Because three things changed together, we do not know which one did it.

### No collapse, but no progress

We suspected that the feed-forward network had lost its ability to learn. It had not: rank of the last features 476 to 486 of 512, 3.9 % dormant units, and the calibration error of the value fell from 0.057 to 0.012 during training. It was healthy and still stopped below 93 %. What helped was a different network and, later, better inputs.

### Teaching it to switch items off

The game lets a player switch items off, and the released network may not do this. In a side run it was allowed to switch 21 items, with 50,000 paired games per checkpoint against the nearest checkpoint of the main run (old rules):

| checkpoint | difference |
|---|---|
| start | −0.06 ± 0.14 |
| 2 | −0.14 ± 0.14 |
| 3 | −0.40 ± 0.15 |
| 4 | −0.50 ± 0.15 |

It was stopped by a rule fixed before the run. More freedom made the policy worse, at least within less than a billion decisions.

### Repairing lost games

We went back to the start of the stage in which a game was lost and played on with new chance: 46 % of these games were then won (old rules). So many lost games were still open at the start of that stage. This does not separate bad luck from mistakes. Correcting single decisions there with a search gained +0.35 ± 0.12 points at most. Forbidding the riskiest pick made things worse (−0.86 ± 0.09): the item looked guilty because it was often there when things went wrong.

## What we would do again

1. **Pair every comparison and measure the noise between runs early.** Many of our early "gains" were smaller than it.
2. **Fix the interface before scaling.** The win rate stood still for more than 10 billion decisions and rose again after we added missing inputs and simpler actions.
3. **Look at rare prompts one by one.** The average win rate hid a prompt that was answered wrongly every time.
4. **Compare legal actions with the real game, not only payouts.** The policy finds every difference.
5. **Write down the stop rule before the run.** It made the negative results above cheap.
