<div align="center">

# Lucky Lodger

**PPO from scratch, no human games: a 1.66M-parameter transformer and a few look-ahead rules<br>win 96 % of [Luck be a Landlord](https://store.steampowered.com/app/1404850/) runs at the highest difficulty**

[![tests](https://github.com/yzhhr/lucky-lodger/actions/workflows/tests.yml/badge.svg)](https://github.com/yzhhr/lucky-lodger/actions/workflows/tests.yml)

| 96.16 % | 966 / 1,000 | 41 billion | 1.66 million | about 490× |
|:---:|:---:|:---:|:---:|:---:|
| wins on floor 20,<br>simulated | wins, replayed in<br>the original game | training<br>decisions | parameters,<br>no tree search | original speed,<br>our Rust simulator |

[Design choices](docs/experiments.md) · [Win rate](docs/winrate.md) · [Training](docs/training.md) · [Play the original game](docs/original-game.md) · [Strategy guide](docs/strategy.md) · [中文](README.zh-CN.md)

</div>

Luck be a Landlord is a single-player deck-building game around a slot machine. Every spin pays coins, you choose which symbols and items to add, and the rent keeps rising. Floor 20 is the highest of its 20 difficulty levels. This is an unofficial player for it. The network makes nearly all decisions; hand-written rules answer a few item prompts.

<img alt="Win rate on floor 20 against decisions learned from: 53 % after 0.25 billion, 94 % after 14 billion, 95.9 % after 36 billion under rules with a bug, 95.0 % after the fix, 96.16 % at 41 billion" src="docs/img/progress-light.svg">

**The drop at 36 billion is a bug fix.** The network had found a mistake in our simulator and used it. [What happened](docs/winrate.md#the-bug)

## Results

| player | where | win rate on floor 20 | games |
|---|---|---|---|
| **full player: network + all rules (`default`)** | our simulator | **96.16 ± 0.03 %** | 425,000 |
| **full player (`default`)** | **original game, replayed** ¹ | **96.6 ± 0.6 %** | 1,000 |
| network without the four item rules (one-step removal kept) | our simulator | 94.89 ± 0.07 % | 100,000 |
| our earlier AlphaZero-style network, with search | our simulator, older rules | 80 to 82 % | |

¹ The choices were made with our simulator, which the rules need for looking ahead. Every action was then carried out in the original game, with its random source replaced by one seeded generator. All games agreed to the end; in one of the 1,000 our driver made a switch that a player could not make. These replays check the simulator; they are not a second, independent measurement of the win rate. Without any look-ahead, playing the original directly, it won 547 of 576 games (95.0 ± 0.9 %). [Both in detail](docs/winrate.md#checked-in-the-original-game)

**Looking ahead does not reveal the future.** Every trial runs on a copy of the game with its own private random seed, never the seed of the real game. So the rules learn what happens on average, not what will happen next. [Details and one small exception](docs/winrate.md#how-the-win-rate-is-counted)

**Even without the item rules the network wins 94.89 %.** The rules add 1.3 points, most of it from the swap prompt. A rule has answered that prompt since 34.6 billion decisions, so the network no longer practised it. [All ablations](docs/experiments.md#what-each-rule-is-worth-now)

Game version 1.2.24. We know of no measured win rate of human players to compare with. None of these games was used to choose the checkpoint. 75,000 of the 425,000 were also used to decide which rules `default` keeps; without them it is 96.18 %. [How we count](docs/winrate.md#how-the-win-rate-is-counted)

## How it got there

1. **Our AlphaZero-style setup stopped at about 77 %**, or 80 to 82 % with search. PPO with a new transformer, from random weights and without search, passed that after about 1.4 billion decisions and reached 94 % after 14 billion.
2. **Then it stood still for more than 10 billion decisions.** It moved again after we changed the interface: the state of each symbol as input, removing a symbol as one action, a rule for swaps. It climbed to nearly 96 %.
3. **It had found a bug.** Our simulator offered "skip" where the game forces a pick, and the policy loved the item behind it. With the right rule the same network won only 95.0 %.
4. **Rules for a few items, and training with them switched on**, brought it to 96.16 %. Another 3.8 billion decisions gave no confirmed improvement.

In the chart, the vertical axis is stretched towards 100 %. Each point up to the bug fix is 50,000 games or more (± 0.1 to 0.2), later ones 75,000 or more.

## What we learned

- **A policy is the best tester of your rules.** A few wrong legal actions, one above all, were worth a point of win rate, and nothing in the training curves showed it. [The bug](docs/winrate.md#the-bug)
- **Better inputs and actions helped; we saw no sign that size would.** Larger networks predicted no better (their win rate was not measured), while adding missing inputs gained 0.64 ± 0.11 points in a short retraining, one run per side. [Scaling](docs/experiments.md#scaling)
- **An average hides broken prompts.** At one prompt the policy failed 1,743 times out of 1,743, because its own first click was not in the input. [Failures](docs/experiments.md#failures)
- **In our setups, search helped the weak network much more than the strong one.** Searching at every move gave about 4 points at 77 %. At 96 % it ran only when the network was unsure, about 2.7 times per game, and any gain was too small to show in 30,000 counted games; a small one is likely.
- **Two equal training runs differed by up to 0.34 points in our test.** Many single-run "gains" are smaller. [How to read the numbers](docs/experiments.md#how-to-read-the-numbers)

## The simulator

The game itself is far too slow for this, so we built a simulator, about 100,000 lines of Rust. **On one core it runs about 490 times as fast as the original**: 0.04 s for a whole game instead of 21 s.

- **Its reference build matches the original game decision by decision, random numbers included**: 11,000 of 11,000 whole games, 3.9 million decisions, all played by the released network. For this the original drew from one seeded generator instead of the clock ([details](tests/original_games/README.md#the-seed-does-not-work-in-an-unchanged-game)).
- **There are two builds.** The reference build is about 290 times as fast as the original. The 490 times are those of the training build, which has the same rules but its own random stream. All win rates marked "our simulator" come from this build. [What supports it](docs/training.md#our-simulator)

[How this was measured](docs/training.md#our-simulator). The simulator is not part of this release. To let the network play you need either your own simulator, or an adapter to your own copy of the game: [Playing the original game](docs/original-game.md) describes one step by step.

## Read more

| page | what is in it |
|---|---|
| [Win rate and its upper bound](docs/winrate.md) | how we count, what every trick gave, what failed, how much may be left |
| [Design choices](docs/experiments.md) | ablations, scaling, choice of settings, failures and what they taught us |
| [Training](docs/training.md) | network, PPO settings and tricks, data, speed |
| [Playing the original game](docs/original-game.md) | how to connect the network to the real game, in words |
| [Running the network](docs/inference.md) | how to connect a simulator, with full tables of every input, output, prompt and action |
| [Behaviour analysis](docs/behaviour.md) | what it picks at each stage and at first sight, which cards it combines, where it loses, how sure it is |

For players: the full [strategy guide](docs/strategy.md) with all tables, also [in Chinese](docs/strategy.zh-CN.md).

## Reproduce it

Everything here plays through one small interface, and the game behind it is not included.

| goal | what you need | how |
|---|---|---|
| let it play the original game | an adapter to your own copy | [original-game.md](docs/original-game.md), tier `live`. Expect about 95 % |
| reproduce 96.16 % | a faithful simulator that can be copied | [interface.md](docs/interface.md), check it with `tests/check_sim.py` and `tests/check_rules.py`, then `python play.py --sim mypackage.mysim:MySimulator --games 1000` |
| compare your simulator with the original | | [20 games replayed in the original game](tests/original_games/README.md): seed, every action, the coins at every decision |
| train it again | a fast simulator | [training.md](docs/training.md#run-it-yourself) lists the settings, the order of the steps and what `train.py` leaves out |
| use another language | | [io.md](docs/io.md) has every index of the ONNX file; `tests/reference_states.json` has 40 states to compare with |

`pip install -r requirements.txt` is enough to play, `requirements-train.txt` to train. Tested with Python 3.11 and 3.12.

There is no game code, game text, game data file or game art in this repository. Names of symbols, items and prompts, and some variable names, appear as identifiers. [20 games of the network](tests/original_games/README.md) are included as seed, actions and coins; all other tests use invented states and rules.

## Related project

[LandlordAI](https://github.com/Zeno37/LandlordAI) by Zeno37 is an advisor for the same game version and floor that you can use while you play: a small window beside the game that reads its save and log files and suggests a move (Windows, Chinese interface). Its author reports about 87 % in their own simulator. That number and ours come from different simulators, so they cannot be compared directly. The two projects are independent.

## Licence and citation

Copyright 2026 [yzhhr](https://github.com/yzhhr). Code: [Apache License 2.0](LICENSE). Checkpoint and documentation: [CC BY 4.0](LICENSES/CC-BY-4.0.txt).

If this helps your mod, tool or paper, we would be glad if you cited ([CITATION.cff](CITATION.cff)) or linked [this repository](https://github.com/yzhhr/lucky-lodger).

This is an unofficial fan project, not connected with or endorsed by the makers of the game. The licences cover only our own work, not the game, its names, text or art.
The network design and the training setup owe much to [SpireNet](https://arxiv.org/abs/2612.14299).

## Acknowledgements

Thanks to [卡瓦尼无敌](https://space.bilibili.com/258931857) on Bilibili for streaming this game and sharing results of early AIs. I enjoyed watching.

Thanks also to the players in the game's community group, whose discussions suggested ideas for the hand-written rules.
