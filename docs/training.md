# Training

Network, PPO settings, data, scaling and speed. What each step did to the win rate is in [winrate.md](winrate.md).

- [The loop](#the-loop)
- [Network](#network)
- [PPO](#ppo)
- [Reward](#reward)
- [Which games it learns from](#which-games-it-learns-from)
- [Rules inside the training](#rules-inside-the-training)
- [Scaling experiments](#scaling-experiments)
- [Scale and efficiency](#scale-and-efficiency)
- [Our simulator](#our-simulator)
- [Run it yourself](#run-it-yourself)

## The loop

Asynchronous PPO, without any search:

    actors  -- states -->  inference server      many games at once; actors never run the network
    actors  <-- actions --  inference server     all waiting states in one batch
    actors  -- finished games -->  learner       whole games in files
    learner -- new weights -->  inference server

1. **Actors** play whole games with actions sampled from the policy.
2. **An inference server** joins the states of all actors that wait at that moment into one batch.
3. **The learner** runs one PPO pass over 77,824 decisions per iteration.
4. Win rates are measured on averaged weights (decay 0.998 per update) with greedy play.

## Network

An entity transformer with 1.66 million parameters. Its design follows [SpireNet](https://arxiv.org/abs/2612.14299) closely; the normalised queries and keys, the token set and the inputs are ours.

**A state is a set of tokens**, without positions:

| token | how many | what goes in |
|---|---|---|
| global | 1 | coins, rent, spins left, rents paid, tokens, fine print, landlord, and the whole board |
| prompt | 1 | which window is open |
| owned symbol | one per type | number of copies, and 12 numbers about their state: bonuses, multipliers, stored values, times seen |
| owned item | one per item | count, stored value, switched off or not |
| offered symbol, offered item, button | one each | what can be chosen now |
| reel | 5 | for prompts that ask for a reel |

- **The 20 board cells are not tokens.** They enter through the global token. This saves about a third of the tokens, and the board matters only at a few prompts.
- **An offered card and the same card in the deck share one identity embedding**, so what is learned about one helps the other. A role embedding tells them apart.

**Body**: 4 pre-norm layers, width 128, 4 heads, feed-forward width 512, GELU. Queries and keys are normalised with a learned gain, which keeps attention stable from random weights. No dropout.

**Heads**:

| head | output |
|---|---|
| policy | a pointer: each legal action is scored from the token it points to, its source token, the global token and an embedding of the action |
| action value | from the same pointer, the value after each action. Needed for a search |
| value | a distribution over 68 bins instead of one number |
| win | probability to win |

Two more outputs were fitted after training and do not change how it plays: see [win-prediction.md](win-prediction.md). Every input and output is listed in [io.md](io.md).

## PPO

| setting | value |
|---|---|
| discount / GAE lambda | 1 / 0.95 |
| clip / dual clip | 0.2 / 3 |
| loss weights | value 0.5, win 0.25, action value 1.0, entropy 0.003 |
| batch | 77,824 decisions per iteration, minibatch 8,192, one pass |
| optimiser | AdamW, epsilon 1e-5, weight decay 1e-4 on matrices only, gradient clip 1 |
| learning rate | follows the KL divergence of an iteration, target 0.01, between 1e-5 and 1.5e-4 |

These are the settings of the last part of the run. The first part differed a little: GAE lambda started at 0.99, the upper limit of the learning rate was 2.1e-4, and the value head had 51 bins.

**Tricks we used**

- **Skip the obvious.** Decisions whose action already had probability 0.9 or more are kept only one time in five; their value loss gets weight 5 to make up for it. Late in training this drops more than half of the learner's work.
- **Recompute the values.** Before GAE, all values are computed again with the present weights, because the games were played with older ones.
- **Drop old data.** Decisions older than 600 updates are thrown away.
- **Stay alive.** The log-ratio is clamped, and an update with a non-finite gradient is skipped.
- **Let the learning rate steer itself** by the KL divergence. This made a hand-written schedule unnecessary.

None of these was tested alone at full scale. What we did compare is in [experiments.md](experiments.md#choosing-the-settings).

## Reward

| part | reward |
|---|---|
| win | +20 |
| win, extra for coins | 20 min(0.1215 ln(1 + coins after the last mandatory rent), 1) |
| each rent paid | +1 |
| loss | -0.45 sqrt(missing share of the rent) |
| loss, in three of four games since 26.7 billion decisions | a further random penalty, largest at the most dangerous rents. The network sees it as an input, which is 0 in play. It [showed no gain](winrate.md#what-did-not-help) |
| useless clicks (switch, use, cell selection) | -0.05 each |
| removal panel closed without removing | -0.2 |

All parts except the two for a win are multiplied by a factor that falls from 1 to 0.25 over the first 3.0 billion decisions.
The coin bonus came in after 13.7 billion decisions. It keeps a difference between a narrow and a safe win. It also makes the policy like coin symbols more than a pure win-rate player would.

## Which games it learns from

- **Restarts of lost games.** Half of the new games start from a state of a lost game where the win probability was still at least 0.6, with new chance. The policy practises where games go wrong.
- **Early stop.** Fresh games stop at a win probability of 0.99; the value there replaces the rest. One in ten is played out, so that the win head stays honest.
- **Changed items.** In some games an item is added or taken away, so that the policy sees unusual builds. GAE is cut there. This part needs write access to the simulator state and is not in the code here.

None of the three was tested alone. We know that the whole recipe works, not how much each part gives.

## Rules inside the training

A few prompts are answered by rules or turned into one action: removal, swap devices, credit card essence, oil can essence. In the last 4 billion decisions all of them were part of the game that the policy plays.

- The policy never sees the prompts that a rule answers. For PPO, the rule is simply part of the environment.
- The rules use private random numbers. They never look at the real future.
- Training uses cheaper versions, for example 48 random pairs instead of all 190 at a swap prompt.

What the rules do is in [rules.md](rules.md), what they gave in [winrate.md](winrate.md#what-each-trick-gave).

## Scaling experiments

More of them, with other network types and with search, are in [experiments.md](experiments.md#scaling).

**Larger networks did not help.** We grew the trained network into three larger ones that start as exactly the same function, trained all of them on the same 250 million decisions, and compared the losses on 200,000 other games:

| network | parameters | win loss | squared error of the value |
|---|---|---|---|
| released size: width 128, 4 layers | 1.66 M | 0.06373 | 0.2695 |
| 8 layers | 2.45 M | −0.01 % | +0.01 % |
| feed-forward 2,048 | 3.24 M | −0.01 % | −0.01 % |
| width 256, 6 layers, feed-forward 1,024 | 6.64 M | +0.03 % | +0.02 % |

- **The test can see real differences.** An older checkpoint of the same size starts 0.53 % worse in win loss, and training on the same data closes that gap.
- **Its limits**: it looks at prediction, not at win rate, on far less data than the full run. All larger networks grew out of the released one, none was trained from random weights. So it shows no sign that size is the limit; it does not prove that size can never help.

**More decisions stopped helping**, twice: near 94 % until the inputs and the interface changed, and again at the end. The curve is in [winrate.md](winrate.md#from-zero-to-96-).

**More inputs**: 68 further candidates told us nothing that the network did not already know. The same test does find the missing symbol state in the old 94 % network, clearly (8 standard errors).

## Scale and efficiency

**The released network learned from 41.0 billion decisions in 310 million games**, starting from random weights. This counts only the training line that leads to the released checkpoint;
side experiments and abandoned branches are left out. Many of the games start in the middle, from a state of an earlier lost game, and many stop early when the win is practically certain,
so they are shorter than full games. 36.4 billion of the decisions (89 %) were played before [the bug](winrate.md#the-bug) in the simulator was fixed, 4.6 billion after it.

What was optimised for speed:

- the simulator itself, several times;
- one inference server for all actors, with token counts rounded up to a few sizes so that every batch runs through a compiled graph;
- obvious decisions, which are mostly dropped before the gradient step (see [PPO](#ppo)): late in training only 37 to 47 % of the rows went through it;
- whole games in files of about 500, the only thing actors and learner share besides the weights, so neither waits for the other;
- games that are practically won, which stop early;
- the scan for the swap devices, whose results are reused when a recorded game is played again;
- the learner: compiled graphs per batch shape, bfloat16 in the transformer, rows sorted by token count before their values are computed.

## Our simulator

It is not public. The main facts:

| | |
|---|---|
| language, size | Rust, about 100,000 lines without blank lines, comments, tests and generated tables |
| implemented | all 167 symbols, 227 items, 27 prompt types, floors 1 to 20. The replays below test one policy on floor 20, so whatever that policy rarely meets is tested less |
| compared with the original game | 11,000 whole games of the released network (10,000 of tier `low`, 1,000 of `default`), consecutive game numbers, none left out: 11,000 of 11,000 agree at every decision in state, offered choices and random numbers, 3,893,978 decisions, and so do the final states. 412 of the games are losses |
| speed, one core | original game 17.1 ± 0.2 decisions per second; reference build 4,960 ± 130, **about 290 times** as fast; training build 8,340 ± 420, **about 490 times** |
| cost of `clone()` | copy on write: the call takes under 1 µs, and later steps copy what they change. Playing the same games with every step on a fresh copy costs 2 to 3 % more time in the reference build and under 1 % in the training build |

**How the random numbers were compared.** The original sets its random numbers anew from the clock during a game, so an unchanged copy never repeats a game. For the comparison its random calls were connected to one generator that is seeded once, and draws that only affect sound and pictures to a second one. The rules were not changed. [20 of these games](../tests/original_games/README.md) are included.

There are two builds. The **reference build** reproduces the original decision by decision, random numbers included. The **training build** was used for training and for all win rates. It has the same rules but its
own, faster random stream, so its games are not identical. We compared the win rates: tier `low` wins 96.23 ± 0.16 % of 15,000 games in the reference build and 96.01 ± 0.03 % of 325,000 in the training build. The difference of 0.22 ± 0.16 points is within the error. Both builds were also run in step through random games on floor 20, with the same random numbers: the legal actions were the same in all 147,763 states. The training build itself was not compared with the original.

**How the speed was measured.** Whole games, from the first to the last decision, as the released network plays them (tier `default`, greedy, floor 20): 50 consecutive game numbers, none selected or left out, 17,648 decisions, all 50 won.

- The actions were recorded first and then replayed, so no network runs on either side. The original game, run without display, and the reference build got the same action lists and ended in the same states.
  Both replays, for the comparison and for the speed, use the official release build of the engine (version 3.4.4). The debug build stops a function at some comparisons of different types where the release build goes on:
  with it, 7 of the 11,000 games paid a few coins less in one spin.
  The training build has another random stream; it replayed its own 50 games of the same network, and is compared per decision.
- One core each, on the same machine with nothing else running, up to eight games side by side, three repeats, start-up not counted. The factor is the ratio of the total times; ± is one standard error over games (290 ± 5 and 488 ± 25).
- The original needs 20.6 s per game, the reference build 0.071 s, the training build 0.043 s. The time of the original contains its own flow of animation frames, run as fast as the machine allows and without
  drawing. Writing out states was switched off. If the simulator also builds the observation and the legal list at every decision, the factors are 283 and 478.
- The rules of tier `default` also try steps on copies while they decide. Those steps are not part of the replay.

## Run it yourself

You need a fast simulator with the interface of [interface.md](interface.md). Then:

    pip install -r requirements-train.txt
    python train.py --sim mypackage.mysim:MySimulator --full                                 # from random weights
    python train.py --sim mypackage.mysim:MySimulator --full --init checkpoint/policy.onnx   # go on from the released network

`--iters` sets the length: one iteration is 77,824 decisions, so 1 billion decisions are about 12,850 iterations. `--actors` sets the number of actor processes. The script plays the same greedy games before and after training (`--eval`) and saves every `--save-every` iterations.

`lucky/learner.py`, `lucky/actor.py` and `lucky/server.py` are a short rewrite of the code that was used, with the same losses. The original was tied to our simulator. **The rewrite was never run at full scale.** It differs from the released run in these points:

| | released run | `train.py --full` |
|---|---|---|
| inputs and rules | came in one after the other, at 28.6 to 36.9 billion decisions | all there from the start |
| rules of the simulator | with [the bug](winrate.md#the-bug) for the first 36.4 billion decisions | yours |
| weight of the shaped rewards | 1 to 0.25 over 3.0 billion decisions | the same from random weights; 0.25 with `--init` |
| bonus for leftover coins | since 13.7 billion decisions | from the start |
| bins of the value head | 51 at first, later 68 | 68 |
| GAE lambda, upper limit of the learning rate | 0.99 and 2.1e-4 at first, later 0.95 and 1.5e-4 | the later values |
| swap prompts in training | 48 random pairs | the same |
| random extra penalty for losses | since 26.7 billion decisions | left out; it showed no gain |
| games with an added or removed item | yes | left out; needs write access to the simulator |
| switching items in training | allowed | not allowed |
| after a restart | optimiser state restored | not saved; only the weights are |

**If you start again, in this order:** get the legal actions right first; use the final inputs and the removal macro from the beginning; train to about 94 % with the coin rule for swaps, which took 1.2 to 1.6 billion decisions from a 90 % network in three of four runs (the fourth stopped at 93.9 %); then go on with all rules of `low` switched on. Evaluate on at least 50,000 games, always the same ones, and run every comparison twice.
