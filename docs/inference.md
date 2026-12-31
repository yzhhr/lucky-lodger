# Running the network

What you need to make the released checkpoint play, from your simulator to the answer. **For the original game without a simulator, read [original-game.md](original-game.md) first.** The full tables are on three pages:

| page | what is in it |
|---|---|
| [interface.md](interface.md) | what your simulator must offer: 8 methods, every field of the observation, every prompt, every action, forced choices |
| [io.md](io.md) | the ONNX file: every index of the 8,123 inputs with its scaling, the token list, all 1,076 action ids, all outputs |
| [rules.md](rules.md) | the rules and the search around the network, with pseudocode |

With Python you need only the first one: the code here does the rest. For another language, follow all three.

## Overview

    your simulator  --observe()-->        Observation        interface.md
    Observation     --encode()-->         8,123 numbers      io.md
    8,123 numbers   --token_keys()-->     list of tokens     io.md
    legal actions   --action_id()-->      list of ids        io.md
                    --policy.onnx-->      one score per legal action, value, win probability
    scores + rules  --Player.pick()-->    Action             rules.md
    Action          --step(action)-->     your simulator

## Step by step

**1. Install.**

    pip install -r requirements.txt

**2. Write a class with eight methods**: `reset`, `observe`, `legal_actions`, `step`, `clone`, `outcome`, `can_remove`, `can_use`. `lucky/mock.py`, the stand-in used by the tests, shows the form of such a class. Its rules are invented.

**3. Check it.**

    python tests/check_sim.py --sim mypackage.mysim:MySimulator --games 20
    python tests/check_rules.py --sim mypackage.mysim:MySimulator --games 5

| test | what it finds |
|---|---|
| `check_sim.py --sim ...` | breaches of the interface: clones that are not independent, chance that does not come from the seed, unknown names, a wrong legal list. Random play |
| `check_rules.py --sim ...` | trouble between your simulator and the rules of `default`: looking ahead changes the real game or sees its seed, the credit card or mirror essence in the wrong position, a prompt the rules should have answered. It also prints how often each rule acted |
| `test_rules.py` | needs no simulator. Every rule on a small invented case with a known right answer, with the exact order of the clicks. A specification if you rewrite the rules |
| `test_reference.py` | needs no simulator. 40 invented states with their input rows, action ids and network outputs in `reference_states.json`. For an encoder in another language |

All of them are in `tests/`. None of these can find a wrong payout. For that, compare with [20 games replayed in the original](../tests/original_games/README.md): seed, actions and coins.

**4. Play.**

    python play.py --sim mypackage.mysim:MySimulator --games 100 --tier default

or from your own code:

    from lucky.player import Player
    from mypackage.mysim import MySimulator

    player = Player("checkpoint/policy.onnx", tier="default")
    env = player.env(MySimulator())
    env.reset(20, 1)                          # floor, seed
    while not env.done():
        action, p, win = player.pick(env)     # p, win = None if there was only one choice
        env.step(action)

**5. Compare with our win rate.** With a faithful simulator `default` should win about 96.2 % on floor 20. 1,000 games are enough to see a big mistake (± 0.6 points).

## Which tier?

| tier | what it needs | time for a decision |
|---|---|---|
| network alone (no `Player` tier, see below) | one observation and the legal list; no simulator | about 2 ms on one core |
| `live` | the running game; no copy. This is how it [plays the original game](original-game.md) | the same, plus the time for the clicks |
| `low` | a simulator that can be copied | the same, plus short trials at a few prompts |
| **`default`** | the same, with a fast `clone()`: up to about 1,800 steps at one swap prompt | the same, plus up to a few hundred network calls at rare prompts |
| `s400`, `s1600` | the same, fast | 1 to 2 s or 3 to 10 s on a few CPU cores for each searched decision, plus your simulator |

Use `default`. Any gain from the search was too small to show in 30,000 counted games; a small one is likely ([results](winrate.md#results)). Keep the rules on: the network was trained with the simpler `low` versions of most of them and loses 1.30 ± 0.04 points without the four item rules ([ablation](experiments.md#what-each-rule-is-worth-now)).

**Without a simulator** you can still ask the network about a single state: see [the example for one state](interface.md#from-an-observation-to-an-action).

## If it plays badly

These are the mistakes we made or saw most often:

- **A field is missing.** A missing field is read as "none", without an error. [How much each field matters](win-prediction.md#fields-it-needs)
- **Empty cells.** An empty board cell is the symbol `empty`, not nothing.
- **The order of the names.** The order in `lucky/vocab.json` is part of the checkpoint. Do not sort it.
- **Forced choices.** Some offers have no "skip". [The list](interface.md#forced-choices)
- **Equal cards.** If one offer has the same card twice, pass its id twice.
- **A different version.** The checkpoint knows the symbols and items of version 1.2.24 only.
