# Behaviour analysis

What the player picks, combines and avoids, where it loses, and how well it knows its own chances. This page is a summary. All tables are in the [strategy guide](strategy.md) ([中文](strategy.zh-CN.md)).

**Source**: 200,000 whole games of tier `default` on floor 20. **These are habits of one player and things that occur together, not proven effects.** A card that is taken in bad positions can look bad without being bad.

- [First time a card is offered](#first-time-a-card-is-offered)
- [What changes the first pick](#what-changes-the-first-pick)
- [Pick rates at each stage](#pick-rates-at-each-stage)
- [Cards that go together](#cards-that-go-together)
- [Two conditions at once](#two-conditions-at-once)
- [Where it loses](#where-it-loses)
- [Does it know its chances?](#does-it-know-its-chances)

## First time a card is offered

How often a card is taken the first time it appears in a game. This is the cleanest comparison between cards, because no copy has been offered before.

| | often taken | almost never taken |
|---|---|---|
| common symbols | Coal 65 % | Magpie, Flower 1 %, Snail 2 %, Cherry 3 % |
| uncommon symbols | Removal Capsule 76 %, Essence Capsule 73 %, Lucky Capsule 70 %, Bronze Arrow 67 % | Diamonds 1 %, Clubs, Hearts, Spades, Hex of Emptiness 2 % |
| rare symbols | Silver Arrow 82 % | Chicken 9 %, Sun 10 % |
| very rare symbols | Golden Arrow 86 %, Wildcard 80 %, Mega Chest 64 %, Diamond 62 % | none below 10 % |
| common items | Green Pepper 70 %, Dwarven Anvil 65 % | Red Suits, The Tortoise and the Hare 1 %, Ninja and Mouse, Red Pepper, Black Suits 2 % |
| uncommon items | Cardboard Box 73 %, Rusty Gear 71 %, Big Symbol Bomb 66 % | Shattered Mirror, Cursed Katana 5 % |
| rare items | Devil's Deal 97 %, Booster Pack 74 %, Very Big Symbol Bomb 74 % | none below 10 % |
| very rare items | Recycling 72 %, Frozen Pizza 71 %, Telescope 69 % | none below 10 % |
| essences | Credit Card 82 %, Very Big Symbol Bomb 82 %, Big Symbol Bomb 76 %, Cardboard Box 75 % | Flush, Ninja and Mouse 1 %, Black Cat 2 % |

[Full lists](strategy.md#the-first-time-a-card-is-offered-in-a-game)

## What changes the first pick

What is already owned when a card is offered for the first time in a game can turn the choice around. Two kinds of influence are measured: another card, and **the card itself**.

**Another card is owned.** Both rates are for the first offer in a game, at the same rent and with a similar number of spins left. Each offered card is listed once, with its strongest partner.

Taken more:

| owned | offered | without | with | change | N |
|---|---|---|---|---|---|
| Ricky the Banana | Banana | 3 % | 82 % | +79 ± 0.4 | 8,367 |
| Egg Carton | Egg | 7 % | 84 % | +77 ± 0.5 | 4,809 |
| Beehive | Bear | 7 % | 79 % | +72 ± 0.6 | 2,739 |
| Fish Tank | Goldfish | 10 % | 81 % | +71 ± 0.6 | 4,296 |
| Copycat | Cat | 11 % | 83 % | +73 ± 1.7 | 314 |
| General Zaroff | Billionaire | 14 % | 83 % | +70 ± 0.6 | 4,367 |
| Diver | Jellyfish | 13 % | 82 % | +69 ± 0.5 | 6,641 |
| Monkey | Coconut | 14 % | 80 % | +66 ± 0.4 | 21,620 |
| Mouse | Cheese | 7 % | 73 % | +66 ± 0.4 | 4,966 |
| Cheese | Mouse | 6 % | 71 % | +66 ± 0.4 | 5,971 |

Taken less:

| owned | offered | without | with | change | N |
|---|---|---|---|---|---|
| Frozen Pizza Essence | Void Fruit | 46 % | 5 % | -40 ± 1.5 | 1,022 |
| Frozen Pizza Essence | Void Stone | 48 % | 10 % | -39 ± 1.5 | 1,022 |
| Frozen Pizza Essence | Void Creature | 46 % | 8 % | -38 ± 1.5 | 993 |
| Frozen Pizza Essence | Wealthy Capsule | 49 % | 13 % | -36 ± 1.5 | 983 |
| Frozen Pizza Essence | Time Capsule | 45 % | 12 % | -33 ± 1.5 | 999 |
| Magpie | Frozen Pizza Essence | 47 % | 13 % | -35 ± 2.4 | 477 |
| Barrel of Dwarves Essence | Wine | 41 % | 9 % | -32 ± 1.6 | 851 |
| Magpie | Very Big Symbol Bomb Essence | 64 % | 31 % | -33 ± 2.4 | 486 |
| Barrel of Dwarves Essence | Dwarven Anvil | 55 % | 23 % | -32 ± 2.0 | 603 |
| Instant Ramen Essence | Pool Ball | 35 % | 3 % | -33 ± 2.5 | 348 |

**The card itself is owned.** Here the first offer in the game is set against the first offer after the first copy was added, with at least one copy still owned.
The second one comes later in the game, when the pick rate has moved anyway. So "change" compares it with offers at the same rent and a similar number of spins left where no copy is owned.

Taken more once one is owned:

| symbol | first time in the game | first time after it was added | same time, none owned | change | N |
|---|---|---|---|---|---|
| Billionaire | 10 % | 71 % | 26 % | +45 ± 0.7 | 4,446 |
| Mine | 34 % | 79 % | 33 % | +46 ± 1.6 | 528 |
| Golem | 26 % | 69 % | 25 % | +43 ± 0.5 | 6,834 |
| Thief | 11 % | 56 % | 15 % | +41 ± 0.8 | 3,365 |
| Banana | 11 % | 53 % | 13 % | +40 ± 0.4 | 17,186 |
| Eldritch Creature | 40 % | 61 % | 26 % | +36 ± 0.9 | 2,577 |
| Omelette | 12 % | 39 % | 6 % | +33 ± 0.6 | 5,049 |
| Moon | 35 % | 63 % | 31 % | +32 ± 0.6 | 6,831 |
| Piñata | 27 % | 68 % | 36 % | +31 ± 0.7 | 5,241 |
| Watermelon | 30 % | 51 % | 20 % | +31 ± 1.0 | 2,337 |

Taken less once one is owned (all seven):

| symbol | first time in the game | first time after it was added | same time, none owned | change | N |
|---|---|---|---|---|---|
| Geologist | 54 % | 16 % | 41 % | -25 ± 0.4 | 10,387 |
| Diver | 49 % | 12 % | 35 % | -23 ± 0.3 | 9,708 |
| Hooligan | 52 % | 13 % | 36 % | -22 ± 0.2 | 30,112 |
| Pirate | 42 % | 18 % | 33 % | -15 ± 1.0 | 1,473 |
| Miner | 40 % | 15 % | 24 % | -8 ± 0.2 | 40,769 |
| Mrs. Fruit | 31 % | 13 % | 21 % | -8 ± 0.4 | 5,750 |
| Magic Key | 40 % | 28 % | 34 % | -5 ± 0.8 | 3,203 |

- **Most symbols attract their own kind.** Of the 140 symbols that can be compared, 100 are taken more once one is owned, 7 less, and the other 33 show no clear change of 5 points or more, or had too few cases. For 17 of the 100, the symbol itself is the strongest pull of all cards, for example Diamond, Comedian and Watermelon.
- **One is often enough** for Geologist, Diver, Hooligan and Pirate: a second one is taken much less often than the first.
- **Not a proven effect.** Decks in which a symbol was added suited it better to begin with. That pushes the change upwards and can hide some "one is enough" cases.
- Symbols owned from the start (Cat, Cherry, Coin, Flower, Pearl) are left out. Items and essences are not here either: after they had been added, none was offered again while it was still owned.

[The strongest influences on every card, itself included](strategy.md#appendix-what-moves-the-first-time-pick-rate), [the same symbol again](strategy.md#the-same-symbol-again-after-the-first-copy-was-added)

## Pick rates at each stage

The same card can be a must early and useless late. Share of offers in which it is taken:

| card | | | |
|---|---|---|---|
| Coal | 94 % before the first rent | 52 % at rent 300 | 4 % at rent 700 |
| Removal Capsule | 87 % at rent 300 | 85 % at rent 700 | 83 % at rent 777 |
| Essence Capsule | 85 % at rent 300 | 81 % at rent 700 | 7 % at rent 777 |
| Bee | | 0.1 % at rent 600 | 67 % in the landlord fight |
| Comfy Pillow | 10 % at rent 300 | | 94 % in the landlord fight |
| Credit Card Essence | 98 % at rent 375 | | 32 % in the landlord fight |

**Most wanted**, by the rent that is due next:

| rent due | symbols | items |
|---|---|---|
| 25 | Coal, Dog, Toddler, Gambler | |
| 100 | Geologist, Diver, Comedian, Mrs. Fruit | Cleaning Rag, Green Pepper, Triple Coins, Fruit Basket |
| 225 | Golden Arrow, Diver, Geologist, Silver Arrow | Lucky Carrot, Credit Card Essence, Booster Pack, Swapping Device |
| 375 | Golden Arrow, Silver Arrow, Wildcard, Diver | Recycling, Golden Carrot, Credit Card Essence, Lucky Carrot |
| 600 | Golden Arrow, Silver Arrow, Wildcard, Essence Capsule | Recycling, Telescope, Devil's Deal, Golden Carrot |
| 777 | Removal Capsule, Buffing Capsule, Silver Arrow, Golden Arrow | Devil's Deal, Oil Can Essence, Swapping Device Essence, Coffee Essence |

**It also skips and rerolls differently over time.** Symbol offers are skipped in under 1 % of cases before the first rent, 23 % at rent 150 and 39 % at rent 700. When a reroll is possible, it is used in 3 % of the symbol offers at rent 300 and in 45 % at rent 777.

[All stages](strategy.md#most-wanted-at-each-stage), [all pick rates](strategy.md#appendix-all-pick-rates)

## Cards that go together

Pick rate of a card without and with a partner in the deck, at the same rent and with a similar number of spins left.

| owned | offered | without | with | when |
|---|---|---|---|---|
| Ricky the Banana | Banana | 2 % | 98 % | rents 25 to 100 |
| Ricky the Banana | Banana Peel | 0 % | 90 % | rents 25 to 100 |
| Toddler | Piñata | 9 % | 95 % | rents 25 to 100 |
| Egg Carton | Egg | 10 % | 92 % | rents 25 to 100 |
| Lucky Cat | Cat | 6 % | 85 % | rents 25 to 100 |
| Cheese | Mouse | 6 % | 81 % | rents 25 to 100 |
| Miner | Golem | 11 % | 79 % | rents 25 to 100 |
| Diver | Oyster | 2 % | 91 % | rents 150 to 375 |
| Fish Tank | Goldfish | 4 % | 88 % | rents 150 to 375 |

Pairs were searched in one half of the games and checked in the other; these numbers come from the second half. Decks with one partner often share other cards, so the partner need not be the whole reason.

[All pairs, also those that push a card away](strategy.md#pairs)

## Two conditions at once

Some choices change only when two things come together:

| offered | first | second | usual | only the first | only the second | both |
|---|---|---|---|---|---|---|
| Sloth | Flower | Checkered Flag | 6 % | 7 % | 68 % | 92 % |
| Omelette | Egg | Frying Pan Essence | 7 % | 30 % | 65 % | 93 % |
| Billionaire | Bounty Hunter | Zaroff's Contract | 8 % | 14 % | 36 % | 88 % |
| Essence Capsule | win estimate below 50 % | income too low | 85 % | 34 % | 42 % | 17 % |

The last line is what danger does: a player in trouble stops investing. Of the choices made after a fall, no single one separates the games that were saved from those that were lost.

[Taken only together](strategy.md#taken-only-when-two-things-come-together), [avoided only together](strategy.md#usually-taken-but-not-when-two-things-come-together), [different situations](strategy.md#different-situations-different-picks)

## Where it loses

| rent due | lost here, of the games that get here | share of all losses |
|---|---|---|
| 25 to 225 | at most 0.14 % each | 7 % |
| 300 | 0.61 % | 16 % |
| 375 | 0.29 % | 7 % |
| 450 | 0.48 % | 12 % |
| 600 | 0.78 % | 20 % |
| 650 | 0.67 % | 17 % |
| 700 and 777 | 0.16 % and 0.09 % | 6 % |
| landlord fight | 0.36 % at the first payment, 0.19 % at the second | 14 % |

- **Best early sign: money at the start of a stage.** With less than 10 % of the next rent in hand, 23 % of the games were lost in the end at rent 600. With all of it in hand, under 0.1 %.
- **Best late sign: three spins before the rent, add coins and three times the recent income per spin.** At rents 600 and 650, games that came to 80–90 % of the rent missed it in about 45 % of the cases, and in 0.1 % at 110–125 %.
- **Two miners and a big deck go with losses.** At the start of rent 650, with 2 Miners and more than 30 symbols, 89 % of the games were won; 97 % is usual at the same income and coins.

[Warning signs](strategy.md#warning-signs), [extreme states](strategy.md#extreme-states)

## Does it know its chances?

Two outputs of the checkpoint answer this at every decision: the probability to win, and the stage at which the game is most likely to end.

- **Before the first choice** it predicts 96.10 % on average; 96.10 ± 0.08 % of these games were won.
- **Between 95 and 100 %** the prediction is right within 0.4 points in every step we checked. Below 20 % it was 2 to 3 points too low in one of two checks.
- **A bad estimate is not the end.** In 7.4 % of the games it fell below 50 % at some point, and 49.7 ± 0.4 % of those games were still won. After a fall to 5–10 %, 25 % were still won.

These outputs hold for tier `default` on floor 20 only. How to use them, and the full calibration tables: [win-prediction.md](win-prediction.md).
