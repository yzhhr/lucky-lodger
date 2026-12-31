# How likely is a win, and where is the danger?

The checkpoint has two extra outputs. They were fitted afterwards on finished games and do not change how it plays.

| output | shape | meaning |
|---|---|---|
| `win_default` | [B] | probability that this game is won |
| `death_by_stage` | [B, 13] | probability that it ends at this stage: 0–11 = rent 1–12 cannot be paid, 12 = lost against the landlord |

Both are probabilities, not logits, and together they sum to 1. Stages already passed are exactly 0.

**They are only valid for the player they were fitted on: tier `default`, greedy, floor 20.** For a human, another tier or another floor they are at best a hint. The older output `win` was trained
with the policy on sampled games and restarts; use `win_default` when you want a number to believe.

## Use

    from lucky.interp import STAGES, Interp
    r = Interp("checkpoint/policy.onnx")(observation)
    print(r.win, STAGES[r.worst], r.death)

or for one state in a JSON file with the fields of [`Observation`](interface.md#observation):

    python -m lucky.interp state.json

### Fields it needs

A state typed by hand is easily incomplete, and a missing field is read as "none" without an error. We left out one field at a time in 306 real states:

| left out | mean change of `win_default` | largest change |
|---|---:|---:|
| `symbols` | 28 points | 100 |
| `items` | 18 | 100 |
| `board` | 5.8 | 74 |
| `spins` (0 instead) | 3.3 | 91 |
| the three tokens | 3.1 | 46 |
| `instances` | 2.6 | 73 |
| `options` | 1.0 | 24 |
| `destroyed_symbols` | 0.8 | 22 |
| `saved_value` of the items | 0.7 | 34 |
| `count` of the items | 0.4 | 7 |
| `destroyed_items` | 0.3 | 7 |

The changes are largest in games that go badly, and mostly towards a lower number. The largest ones come from single states, so take them as "can be far off". The command above names the fields that a
JSON file does not mention. Write `[]` or `0` if there is really nothing.

## Calibration

Measured on 60,000 finished games of tier `default` that were held out from training. One game gives several states, so the standard errors treat a game as one unit.

At the first decision of a game the mean prediction is 96.10 %, and 96.10 ± 0.08 % of these games were won. The older output `win` says 95.56 % there. That is the gain of the new output, together with the stages: it separates wins from losses no better than `win` does (AUC 0.954 and 0.954).

Openings do not differ much: 98 % of the first-decision estimates lie between 94.9 and 98.2 %. Divided into five equal groups by the estimate:

| group | predicted | won |
|---|---:|---:|
| 1 | 95.22 % | 95.51 ± 0.19 % |
| 2 | 95.62 % | 95.32 ± 0.19 % |
| 3 | 95.92 % | 95.90 ± 0.18 % |
| 4 | 96.45 % | 96.60 ± 0.17 % |
| 5 | 97.30 % | 97.19 ± 0.15 % |

All stages together, finer steps near 100 %. The last two columns are a second check on the other 140,000 games, each predicted by a head that was not trained on it. It agrees:

| `win_default` | states | games | mean predicted | won | second check: predicted | won |
|---|---:|---:|---:|---:|---:|---:|
| 0–10 % | 819 | 566 | 3.46 % | 3.91 ± 0.83 % | 3.54 % | 5.68 ± 0.61 % |
| 10–20 % | 561 | 451 | 15.24 % | 15.69 ± 1.92 % | 15.12 % | 17.81 ± 1.32 % |
| 20–30 % | 671 | 538 | 25.18 % | 30.25 ± 2.14 % | 25.29 % | 25.92 ± 1.34 % |
| 30–40 % | 768 | 624 | 34.91 % | 40.03 ± 2.13 % | 35.13 % | 34.24 ± 1.33 % |
| 40–50 % | 1,037 | 831 | 45.38 % | 48.31 ± 1.90 % | 45.27 % | 46.04 ± 1.24 % |
| 50–60 % | 1,382 | 1,108 | 55.37 % | 54.02 ± 1.64 % | 55.33 % | 54.90 ± 1.07 % |
| 60–70 % | 2,471 | 1,840 | 65.59 % | 65.92 ± 1.22 % | 65.53 % | 64.29 ± 0.82 % |
| 70–80 % | 5,259 | 3,563 | 75.72 % | 74.88 ± 0.84 % | 75.74 % | 75.89 ± 0.54 % |
| 80–90 % | 15,371 | 9,091 | 86.08 % | 86.01 ± 0.43 % | 86.06 % | 86.13 ± 0.28 % |
| 90–95 % | 38,254 | 22,720 | 93.08 % | 93.03 ± 0.23 % | 93.08 % | 92.93 ± 0.15 % |
| 95–96 % | 64,238 | 40,782 | 95.53 % | 95.43 ± 0.19 % | 95.53 % | 95.57 ± 0.12 % |
| 96–97 % | 59,021 | 36,450 | 96.51 % | 96.13 ± 0.17 % | 96.52 % | 96.57 ± 0.11 % |
| 97–98 % | 27,538 | 20,326 | 97.53 % | 97.19 ± 0.16 % | 97.53 % | 97.47 ± 0.09 % |
| 98–98.5 % | 21,417 | 15,720 | 98.26 % | 98.28 ± 0.12 % | 98.26 % | 98.14 ± 0.09 % |
| 98.5–99 % | 18,924 | 14,314 | 98.76 % | 98.76 ± 0.11 % | 98.76 % | 98.80 ± 0.07 % |
| 99–99.5 % | 25,457 | 17,130 | 99.27 % | 99.25 ± 0.08 % | 99.27 % | 99.29 ± 0.05 % |
| 99.5–99.8 % | 27,864 | 18,080 | 99.67 % | 99.62 ± 0.07 % | 99.67 % | 99.64 ± 0.04 % |
| 99.8–100 % | 427,714 | 56,343 | 99.982 % | 99.986 ± 0.003 % | 99.982 % | 99.980 ± 0.003 % |

Small errors remain. Values below 20 % read 2 to 3 points too low in the second check. The held-out games between 20 and 40 % were won 5 ± 2 points more often than predicted, those between 96 and 98 % 0.3 to 0.4 ± 0.17 points less often; the second check shows neither.

Where the game ends, predicted at the first decision:

| stage | mean predicted | happened |
|---|---:|---:|
| rent 1 | 0.00 % | 0.00 ± 0.00 % |
| rent 2 | 0.02 % | 0.02 ± 0.01 % |
| rent 3 | 0.02 % | 0.01 ± 0.00 % |
| rent 4 | 0.10 % | 0.12 ± 0.01 % |
| rent 5 | 0.14 % | 0.14 ± 0.01 % |
| rent 6 | 0.62 % | 0.60 ± 0.03 % |
| rent 7 | 0.31 % | 0.25 ± 0.02 % |
| rent 8 | 0.47 % | 0.48 ± 0.03 % |
| rent 9 | 0.75 % | 0.83 ± 0.04 % |
| rent 10 | 0.67 % | 0.66 ± 0.03 % |
| rent 11 | 0.16 % | 0.16 ± 0.02 % |
| rent 12 | 0.09 % | 0.09 ± 0.01 % |
| landlord fight | 0.55 % | 0.53 ± 0.03 % |

All thirteen entries of `death_by_stage` at all states, pooled (a state is counted once per stage; no standard error because the entries depend on each other):

| probability of ending at a stage | entries | mean predicted | happened |
|---|---:|---:|---:|
| 0–0.1 % | 2,813,948 | 0.01 % | 0.01 % |
| 0.1–0.2 % | 499,380 | 0.14 % | 0.15 % |
| 0.2–0.5 % | 564,639 | 0.33 % | 0.32 % |
| 0.5–1 % | 643,199 | 0.71 % | 0.74 % |
| 1–2 % | 131,150 | 1.39 % | 1.44 % |
| 2–5 % | 71,834 | 3.03 % | 3.11 % |
| 5–10 % | 21,339 | 6.90 % | 6.82 % |
| 10–20 % | 9,381 | 13.77 % | 13.46 % |
| 20–30 % | 2,991 | 24.13 % | 22.37 % |
| 30–50 % | 2,010 | 37.99 % | 37.36 % |
| 50–70 % | 689 | 59.14 % | 58.78 % |
| 70–100 % | 720 | 86.81 % | 91.67 % |
