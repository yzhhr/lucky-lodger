# Strategy guide

From 200,000 simulated games on floor 20, game version 1.2.24, tier `default`. [中文](strategy.zh-CN.md)

**These are habits of this player and things that occur together, not proven effects.** The games come from our own simulator, not from the real game.

## Findings

1. **Three spins before a rent, add up: coins + 3 × your recent income per spin.** At rents 600 and 650, games that came to 80–90 % of the rent missed it in 44 and 46 % of the cases, 90–100 % in 22 and 25 %, 100–110 % in about 4 %, 110–125 % in about 0.1 %.
2. **The dangerous part is rents 300 to 650.** 72 % of all losses happen there, 7 % before and 14 % in the landlord fight.
3. **Starting a stage almost broke is a clear early sign.** With less than 10 % of the next rent in hand, 17 % of the games were lost in the end at rent 300, 20 % at rent 450 and 23 % at rent 600. With the whole rent 600 already in hand: under 0.1 %.
4. **Falling behind is not the end.** In 7.4 % of the games the player's own win estimate was below 50 % at some point; half of those games (49.7 ± 0.4 %) were still won.
5. **It removes the starting symbols.** At least one copy was removed in this share of all games: Flower 96 %, Cherry 78 %, Cat 67 %, Coin 66 %, Pearl 50 %.
6. **Removal Capsules stay wanted, Essence Capsules do not.** Removal Capsule is taken in 87 % of the offers at rent 300 and in 83 % at rent 777. Essence Capsule is taken in 81 % at rent 700 and in 7 % at rent 777.
7. **Coal is an early pick.** Taken in 94 % of the offers before the first rent, 52 % at rent 300, 4 % at rent 700. In the landlord fight it is taken again (47 %). With a win estimate below 50 % it is almost never taken.
8. **Rerolls are kept for the end.** When a reroll was possible, it was used in 3 % of the symbol offers at rent 300, 17 % at rent 650, 27 % at 700 and 45 % at 777.
9. **It skips more and more symbols, but few items.** Symbol offers skipped: under 1 % before the first rent, 23 % at rent 150, 39 % at rent 700. Item offers: 2.4 % at rent 300, 9 % at rent 700.
10. **Some cards wait for one partner.** At rents 150 to 375: Banana with Ricky the Banana 1 % → 86 %, Oyster with Diver 2 % → 91 %, Goldfish with Fish Tank 4 % → 88 %, Egg with Egg Carton 7 % → 90 %.
11. **The landlord fight turns values round.** Bee goes from 0.1 % at rent 600 to 67 % in the fight, Comfy Pillow from 10 % at rent 300 to 94 %, Credit Card Essence from 98 % at rent 375 down to 32 %.
12. **Two miners and a big deck go with fewer wins.** At the start of rent 650, with 2 Miners and more than 30 symbols, 89 % of the games were won; 97 % is usual at the same income and coins. With up to 30 symbols it is 97 % against 98 %. Three or more Miners with more than 30 symbols are rare: at rent 700, 87.2 ± 2.3 % of 203 such games were won, against 97.8 %. These things occur together; that does not show that the Miners are the cause.

## How to read the tables

- **Pick rate**: how often a card is taken when it is offered.
- **Change**: difference in pick rate in percentage points, ± one standard error. Only offers at the same rent and with a similar number of spins left are compared.
- **N**: number of cases. Results with fewer than 200 cases are left out, except where the table shows a smaller N.
- **Stage**: named after the rent that is due next. The landlord fight comes after the 12th rent.
- Pairs, situations and extreme states were searched in one half of the games and checked in the other. Only those that hold in both are listed; the numbers are from the second half (100,000 games).

## Where games are lost

| rent due | games that get here | lost here | share of all losses |
|---|---|---|---|
| 50 | 199,995 | 0.02 ± 0.00 % | 1 % |
| 100 | 199,956 | 0.02 ± 0.00 % | 0 % |
| 150 | 199,922 | 0.11 ± 0.01 % | 3 % |
| 225 | 199,711 | 0.14 ± 0.01 % | 4 % |
| 300 | 199,436 | 0.61 ± 0.02 % | 16 % |
| 375 | 198,217 | 0.29 ± 0.01 % | 7 % |
| 450 | 197,641 | 0.48 ± 0.02 % | 12 % |
| 600 | 196,698 | 0.78 ± 0.02 % | 20 % |
| 650 | 195,162 | 0.67 ± 0.02 % | 17 % |
| 700 | 193,846 | 0.16 ± 0.01 % | 4 % |
| 777 | 193,534 | 0.09 ± 0.01 % | 2 % |
| landlord fight, payment 1 | 193,357 | 0.36 ± 0.01 % | 9 % |
| landlord fight, payment 2 | 192,655 | 0.19 ± 0.01 % | 5 % |

8 more games were lost at later payments of the landlord fight.

## Income and coins to compare with

Medians: half of the games are higher, half lower. A comparison, not a goal.

| rent due | income per spin, games won | games lost | coins at the start of the stage, games won | games lost | symbols owned, games won | games lost |
|---|---|---|---|---|---|---|
| 50 | 14 | 14 | 7 | 7 | 12 | 12 |
| 100 | 22 | 21 | 28 | 27 | 16 | 15 |
| 150 | 28 | 26 | 65 | 56 | 19 | 19 |
| 225 | 37 | 33 | 91 | 70 | 21 | 21 |
| 300 | 43 | 37 | 130 | 84 | 22 | 22 |
| 375 | 56 | 46 | 138 | 69 | 21 | 22 |
| 450 | 66 | 51 | 226 | 93 | 21 | 23 |
| 600 | 81 | 58 | 314 | 89 | 21 | 24 |
| 650 | 97 | 62 | 472 | 82 | 23 | 26 |
| 700 | 121 | 68 | 727 | 95 | 21 | 26 |
| 777 | 139 | 75 | 1,322 | 143 | 22 | 28 |
| landlord fight, payment 1 | – | – | 2,171 | 166 | 23 | 28 |

## Warning signs

How many games with this sign were lost in the end. Only signs with 5 % or more. "What the rent needs" = rent / spins of the stage.

| rent due | sign | N | lost in the end |
|---|---|---|---|
| 100 | the player's own win estimate is below 80 % | 330 | 19.7 ± 2.2 % |
| 150 | income is below 75 % of what the rent needs | 15,738 | 6.0 ± 0.2 % |
| 150 | the stage starts with less than 10 % of the rent | 1,388 | 11.0 ± 0.8 % |
| 150 | the player's own win estimate is below 80 % | 2,390 | 24.4 ± 0.9 % |
| 225 | income is below 75 % of what the rent needs | 15,603 | 6.2 ± 0.2 % |
| 225 | the stage starts with less than 10 % of the rent | 2,914 | 9.9 ± 0.6 % |
| 225 | the player's own win estimate is below 80 % | 4,277 | 26.6 ± 0.7 % |
| 225 | the player's own win estimate is below 50 % | 253 | 50.2 ± 3.1 % |
| 300 | income is below 75 % of what the rent needs | 22,160 | 7.1 ± 0.2 % |
| 300 | the stage starts with less than 10 % of the rent | 2,461 | 17.4 ± 0.8 % |
| 300 | the player's own win estimate is below 80 % | 5,470 | 30.8 ± 0.6 % |
| 300 | the player's own win estimate is below 50 % | 818 | 58.6 ± 1.7 % |
| 375 | income is below 75 % of what the rent needs | 12,796 | 6.4 ± 0.2 % |
| 375 | the stage starts with less than 10 % of the rent | 6,682 | 11.9 ± 0.4 % |
| 375 | the player's own win estimate is below 80 % | 5,010 | 32.2 ± 0.7 % |
| 375 | the player's own win estimate is below 50 % | 755 | 59.6 ± 1.8 % |
| 450 | income is below 75 % of what the rent needs | 5,321 | 10.3 ± 0.4 % |
| 450 | the stage starts with less than 10 % of the rent | 3,018 | 20.5 ± 0.7 % |
| 450 | the player's own win estimate is below 80 % | 4,706 | 38.1 ± 0.7 % |
| 450 | the player's own win estimate is below 50 % | 1,303 | 64.4 ± 1.3 % |
| 600 | income is below 75 % of what the rent needs | 7,826 | 10.0 ± 0.3 % |
| 600 | the stage starts with less than 10 % of the rent | 3,286 | 22.9 ± 0.7 % |
| 600 | the player's own win estimate is below 80 % | 3,836 | 42.1 ± 0.8 % |
| 600 | the player's own win estimate is below 50 % | 1,338 | 67.4 ± 1.3 % |
| 650 | income is below 75 % of what the rent needs | 2,525 | 11.4 ± 0.6 % |
| 650 | the stage starts with less than 10 % of the rent | 2,826 | 21.9 ± 0.8 % |
| 650 | the player's own win estimate is below 80 % | 2,391 | 43.9 ± 1.0 % |
| 650 | the player's own win estimate is below 50 % | 926 | 68.4 ± 1.5 % |
| 700 | income is below 75 % of what the rent needs | 447 | 13.7 ± 1.6 % |
| 700 | income is below what the rent needs | 10,219 | 5.1 ± 0.2 % |
| 700 | the stage starts with less than 10 % of the rent | 2,134 | 14.1 ± 0.8 % |
| 700 | the player's own win estimate is below 80 % | 1,288 | 40.3 ± 1.4 % |
| 700 | the player's own win estimate is below 50 % | 412 | 60.9 ± 2.4 % |
| 777 | income is below 75 % of what the rent needs | 359 | 17.8 ± 2.0 % |
| 777 | income is below what the rent needs | 6,506 | 7.6 ± 0.3 % |
| 777 | the stage starts with less than 10 % of the rent | 580 | 30.7 ± 1.9 % |
| 777 | the player's own win estimate is below 80 % | 995 | 44.0 ± 1.6 % |
| 777 | the player's own win estimate is below 50 % | 385 | 66.0 ± 2.4 % |
| landlord fight, payment 1 | income is below 75 % of what the rent needs | 2,927 | 8.4 ± 0.5 % |
| landlord fight, payment 1 | the stage starts with less than 10 % of the rent | 306 | 60.5 ± 2.8 % |
| landlord fight, payment 1 | the player's own win estimate is below 80 % | 902 | 48.5 ± 1.7 % |
| landlord fight, payment 1 | the player's own win estimate is below 50 % | 429 | 69.5 ± 2.2 % |

### Three spins left: will the money be enough?

Projected coins = coins + 3 x present income per spin, divided by the rent. The cells show how many games failed this very rent; fewer than 50 games are left out.

| rent due | 60–70 % | 70–80 % | 80–90 % | 90–100 % | 100–110 % | 110–125 % | 125–150 % | 150 % or more |
|---|---|---|---|---|---|---|---|---|
| 50 | 1.3 % | 1.0 % | 0.1 % | 0.0 % | 0.0 % | 0.0 % | 0.0 % | 0.0 % |
| 100 |  | 5.9 % | 1.4 % | 0.1 % | 0.0 % | 0.0 % | 0.0 % | 0.0 % |
| 150 |  | 9.6 % | 8.8 % | 2.3 % | 0.2 % | 0.0 % | 0.0 % | 0.0 % |
| 225 |  | 13.5 % | 10.3 % | 4.6 % | 0.4 % | 0.0 % | 0.0 % | 0.0 % |
| 300 | 18.6 % | 21.2 % | 16.7 % | 7.0 % | 0.8 % | 0.0 % | 0.0 % | 0.0 % |
| 375 |  | 29.8 % | 22.4 % | 10.8 % | 1.2 % | 0.0 % | 0.0 % | 0.0 % |
| 450 |  | 45.7 % | 31.9 % | 15.5 % | 2.4 % | 0.1 % | 0.0 % | 0.0 % |
| 600 | 61.1 % | 57.3 % | 43.9 % | 22.1 % | 3.8 % | 0.1 % | 0.0 % | 0.0 % |
| 650 |  | 61.9 % | 45.6 % | 25.3 % | 3.9 % | 0.1 % | 0.0 % | 0.0 % |
| 700 |  |  | 50.9 % | 27.8 % | 4.7 % | 0.1 % | 0.0 % | 0.0 % |
| 777 |  |  | 62.4 % | 27.0 % | 4.2 % | 0.1 % | 0.0 % | 0.0 % |

### Can a game still be won after the estimate has fallen?

In 7.4 % of the games the player's own estimate fell below 50 % at some point. 49.7 ± 0.4 % of those games were still won.

| lowest estimate in the game | games | won in the end |
|---|---|---|
| 0–2 % | 3,563 | 1.3 ± 0.2 % |
| 2–5 % | 1,174 | 12.4 ± 1.0 % |
| 5–10 % | 1,158 | 25.0 ± 1.3 % |
| 10–20 % | 1,947 | 49.4 ± 1.1 % |
| 20–30 % | 1,870 | 71.9 ± 1.0 % |
| 30–40 % | 2,161 | 84.9 ± 0.8 % |
| 40–50 % | 2,941 | 93.2 ± 0.5 % |
| 50–60 % | 4,378 | 97.1 ± 0.3 % |
| 60–70 % | 6,895 | 98.9 ± 0.1 % |
| 70–80 % | 13,339 | 99.7 ± 0.0 % |
| 80–90 % | 38,529 | 99.9 ± 0.0 % |
| 90–100 % | 122,045 | 100.0 ± 0.0 % |

We also compared the choices made after the fall in the games that were saved and in those that were lost: no single choice separates them.

## What it takes

### The first time a card is offered in a game

**common symbols** (pick rate in %)

- often taken (60 % or more): Coal 65
- rarely taken (below 10 %): Crab 7, Owl 7, Crow 6, Banana Peel 6, Coin 5, Seed 5, Pearl 5, Cultist 4, Turtle 4, Goose 4, Bee 4, Oyster 4, Cherry 3, Snail 2, Flower 1, Magpie 1

**uncommon symbols** (pick rate in %)

- often taken (60 % or more): Removal Capsule 76, Essence Capsule 73, Lucky Capsule 70, Bronze Arrow 67, Hustling Capsule 62, Wine 60
- rarely taken (below 10 %): Rain 8, Hex of Midas 8, Hex of Tedium 7, Chick 7, Hex of Thievery 5, Hex of Emptiness 2, Spades 2, Hearts 2, Clubs 2, Diamonds 1

**rare symbols** (pick rate in %)

- often taken (60 % or more): Silver Arrow 82
- rarely taken (below 10 %): Sun 10, Chicken 9

**very rare symbols** (pick rate in %)

- often taken (60 % or more): Golden Arrow 86, Wildcard 80, Mega Chest 64, Diamond 62
- rarely taken (below 10 %): –

**common items** (pick rate in %)

- often taken (60 % or more): Green Pepper 70, Dwarven Anvil 65
- rarely taken (below 10 %): Shedding Season 9, 5th Ace 6, Tax Evasion 6, Guillotine 6, Rain Cloud 4, Black Suits 2, Red Pepper 2, Ninja and Mouse 2, The Tortoise and the Hare 1, Red Suits 1

**uncommon items** (pick rate in %)

- often taken (60 % or more): Cardboard Box 73, Rusty Gear 71, Big Symbol Bomb 66, Piggy Bank 62
- rarely taken (below 10 %): Cursed Katana 5, Shattered Mirror 5

**rare items** (pick rate in %)

- often taken (60 % or more): Devil's Deal 97, Booster Pack 74, Very Big Symbol Bomb 74, Protractor 69, Swapping Device 69, Lucky Carrot 67, Quiver 64, Capsule Machine 64, Void Portal 63, Dishwasher 62
- rarely taken (below 10 %): –

**very rare items** (pick rate in %)

- often taken (60 % or more): Recycling 72, Frozen Pizza 71, Telescope 69, Golden Carrot 67, Copycat 64, Credit Card 62
- rarely taken (below 10 %): –

**essences** (pick rate in %)

- often taken (60 % or more): Credit Card Essence 82, Very Big Symbol Bomb Essence 82, Big Symbol Bomb Essence 76, Cardboard Box Essence 75, Swapping Device Essence 73, Booster Pack Essence 71, Recycling Essence 71, Instant Ramen Essence 69, Oil Can Essence 66, Coffee Essence 66, Cleaning Rag Essence 65, Dishwasher Essence 64, Frozen Pizza Essence 62, Lemon Essence 62, Capsule Machine Essence 61
- rarely taken (below 10 %): Black Suits Essence 10, Ritual Candle Essence 9, Chicken Coop Essence 8, Clear Sky Essence 8, Holy Water Essence 8, Goldilocks Essence 8, Red Suits Essence 7, The Tortoise and the Hare Essence 7, Shrine Essence 7, Adoption Papers Essence 6, Copycat Essence 6, 5th Ace Essence 6, Red Pepper Essence 6, Wanted Poster Essence 5, Sunglasses Essence 4, Cursed Katana Essence 3, Guillotine Essence 3, Black Cat Essence 2, Ninja and Mouse Essence 1, Flush Essence 1, Void Party Essence 1

### Most wanted at each stage

| rent due | symbols (pick rate in %) | items and essences |
|---|---|---|
| 25 | Coal 94, Dog 92, Toddler 92, Gambler 83, Three-Sided Die 78, Anchor 75, Light Bulb 71, Miner 70 | – |
| 50 | Geologist 100, Beastmaster 100, Beehive 100, Chef 100, Diver 100, Dove 100, Golden Egg 100, Joker 100 | Green Pepper 98, Ricky the Banana 90, Dwarven Anvil 84, Purple Pepper 80, Lucky Cat 78, Yellow Pepper 73, Pizza the Cat 71, Kyle the Kernite 71 |
| 100 | Geologist 100, Diver 100, Comedian 100, Mrs. Fruit 100, Dove 99, Silver Arrow 99, Tomb 99, Beastmaster 99 | Cleaning Rag 95, Green Pepper 95, Triple Coins 94, Fruit Basket 90, Black Cat 90, Horseshoe 88, Cardboard Box 87, Coin on a String 86 |
| 150 | Diver 100, Geologist 100, Mrs. Fruit 99, Silver Arrow 99, Comedian 98, Dove 98, Chef 95, Tomb 95 | Lucky Carrot 100, Booster Pack 99, Credit Card Essence 98, Swapping Device 98, Instant Ramen 96, Booster Pack Essence 96, Anthropology Degree 96, Devil's Deal 95 |
| 225 | Golden Arrow 99, Diver 99, Geologist 99, Silver Arrow 98, Wildcard 96, Pirate 96, Diamond 96, Comedian 95 | Lucky Carrot 100, Credit Card Essence 99, Booster Pack 99, Swapping Device 98, Instant Ramen 97, Devil's Deal 97, Anthropology Degree 96, Capsule Machine 95 |
| 300 | Golden Arrow 99, Silver Arrow 99, Geologist 97, Diver 97, Comedian 92, Removal Capsule 87, Dame 86, Essence Capsule 85 | Golden Carrot 100, Recycling 100, Lucky Carrot 99, Copycat 99, Credit Card Essence 98, Frozen Pizza 98, Telescope 97, Booster Pack 96 |
| 375 | Golden Arrow 99, Silver Arrow 98, Wildcard 96, Diver 93, Geologist 93, Mega Chest 89, Diamond 88, Essence Capsule 83 | Recycling 99, Golden Carrot 99, Credit Card Essence 98, Lucky Carrot 98, Telescope 97, Devil's Deal 97, Copycat 96, Frozen Pizza 95 |
| 450 | Golden Arrow 99, Silver Arrow 98, Wildcard 88, Essence Capsule 85, Removal Capsule 82, Diver 82, Geologist 82, Comedian 76 | Recycling 99, Telescope 98, Golden Carrot 98, Credit Card Essence 98, Lucky Carrot 98, Devil's Deal 97, Frozen Pizza 96, Copycat 96 |
| 600 | Golden Arrow 98, Silver Arrow 98, Wildcard 95, Essence Capsule 88, Removal Capsule 85, Mega Chest 82, Diamond 73, Comedian 72 | Recycling 99, Telescope 99, Devil's Deal 99, Golden Carrot 97, Credit Card Essence 96, Lucky Carrot 96, Frozen Pizza 94, Quiver 94 |
| 650 | Golden Arrow 97, Silver Arrow 94, Wildcard 90, Essence Capsule 85, Removal Capsule 83, Buffing Capsule 70, Reroll Capsule 70, Mega Chest 68 | Devil's Deal 99, Telescope 99, Credit Card Essence 97, Recycling 97, Golden Carrot 95, Protractor 94, Swapping Device Essence 94, Booster Pack 94 |
| 700 | Golden Arrow 92, Wildcard 91, Silver Arrow 90, Removal Capsule 85, Buffing Capsule 83, Essence Capsule 81, Reroll Capsule 71, Chemical Seven 66 | Devil's Deal 99, Telescope 98, Recycling 96, Swapping Device Essence 94, Protractor 94, Very Big Symbol Bomb 93, Quiver 93, Booster Pack 93 |
| 777 | Removal Capsule 83, Buffing Capsule 81, Silver Arrow 81, Golden Arrow 75, Midas Bomb 74, Wildcard 71, Chemical Seven 60, Wealthy Capsule 60 | Devil's Deal 100, Oil Can Essence 95, Swapping Device Essence 94, Coffee Essence 93, Booster Pack 93, Very Big Symbol Bomb 93, Telescope 92, Telescope Essence 92 |
| landlord fight, payment 1 | Removal Capsule 72, Jellyfish 60, Bee 56, Three-Sided Die 54, King Midas 53, Turtle 53, Piñata 52, Snail 51 | Devil's Deal 99, Big Symbol Bomb Essence 94, Comfy Pillow 91, Comfy Pillow Essence 88, Small Symbol Bomb Essence 88, Quantum Symbol Bomb Essence 81, Very Big Symbol Bomb Essence 81, Cardboard Box Essence 80 |

### When copies of the same symbol are already owned

Pick rate in %, by the number of copies owned. "Usual" is the rate at the same point of the game. Only the largest changes that also hold in the other half of the games; cells with fewer than 200 cases are empty.

**Middle (150 to 375)**

| symbol | usual | none | 1 | 2 | 3 | 4 | 5 or more |
|---|---|---|---|---|---|---|---|
| Crab | 5 | 3 | 51 | 75 | 94 | 95 | 97 |
| Cultist | 6 | 6 | 81 |  |  |  |  |
| Banana | 13 | 9 | 60 | 83 | 83 |  |  |
| Billionaire | 7 | 7 | 79 |  |  |  |  |
| Oyster | 6 | 6 | 65 |  |  |  |  |
| Thief | 11 | 11 | 62 |  |  |  |  |
| General Zaroff | 60 | 62 | 6 |  |  |  |  |
| Hex of Thievery | 3 | 3 | 57 |  |  |  |  |
| Wolf | 8 | 4 | 21 | 52 | 57 | 52 | 49 |
| Strawberry | 36 | 34 | 76 |  |  |  |  |
| Banana Peel | 7 | 4 | 36 | 49 | 46 | 42 |  |
| Snail | 3 | 3 | 48 |  |  |  |  |
| Coin | 11 | 19 | 4 | 46 | 51 | 56 | 32 |
| Golem | 23 | 22 | 63 |  |  |  |  |
| Dwarf | 22 | 22 | 17 | 55 | 61 |  | 57 |
| Omelette | 33 | 30 | 65 |  |  |  |  |
| Emerald | 36 | 34 | 67 |  |  |  |  |
| Cat | 8 | 3 | 8 | 32 | 44 | 40 |  |
| Mrs. Fruit | 75 | 76 | 35 |  |  |  |  |
| Hex of Midas | 8 | 7 | 40 |  |  |  |  |

**Late (450 to 777)**

| symbol | usual | none | 1 | 2 | 3 | 4 | 5 or more |
|---|---|---|---|---|---|---|---|
| Crab | 7 | 6 | 35 | 23 | 51 | 74 | 85 |
| Moon | 25 | 19 | 68 | 83 |  |  |  |
| Omelette | 6 | 3 | 32 | 64 | 59 | 48 | 30 |
| Cultist | 16 | 14 | 64 | 76 |  |  |  |
| Billionaire | 24 | 23 | 77 |  |  |  |  |
| Mine | 35 | 34 | 87 |  |  |  |  |
| Bounty Hunter | 15 | 13 | 38 | 68 |  |  |  |
| King Midas | 8 | 7 | 58 |  |  |  |  |
| Piñata | 16 | 15 | 66 |  |  |  |  |
| Bee | 4 | 4 | 68 |  |  |  |  |
| Golem | 27 | 25 | 74 | 74 |  |  |  |
| Hearts | 3 | 3 | 65 |  |  |  |  |
| Banana | 19 | 15 | 57 | 63 | 66 | 65 | 61 |
| Cat | 7 | 3 | 8 | 22 | 35 | 47 | 58 |
| Eldritch Creature | 32 | 26 | 63 | 76 |  |  |  |
| Frozen Fossil | 12 | 12 | 64 |  |  |  |  |
| Farmer | 23 | 20 | 54 | 68 |  |  |  |
| Thief | 15 | 13 | 59 |  |  |  |  |
| Spades | 3 | 3 | 58 |  |  |  |  |
| Owl | 3 | 2 | 10 | 27 | 49 |  |  |

### The same symbol again, after the first copy was added

A card can also be its own partner. Three numbers are compared:

- **first time**: pick rate the first time it is offered in a game.
- **again**: pick rate at the first offer after it was first added to the deck, with at least one copy still owned.
- **same time, none owned**: pick rate at the same rent and with a similar number of spins left, but without a copy. The second offer comes later in the game, so "change" is measured against this number and not against the first time.

Of the 140 symbols that can be compared, 100 are taken more once one is owned and 7 are taken less; the rest show no clear change of 5 points or more, or had too few cases. Games in which it was added suited it better to begin with, so owning one need not be the whole reason. Symbols owned from the start are left out. Items and essences are not offered again while they are owned.

**taken more**

| symbol | first time | again | same time, none owned | change | N |
|---|---|---|---|---|---|
| Billionaire | 10 % | 71 % | 26 % | +44.6 ± 0.7 | 4,446 |
| Mine | 34 % | 79 % | 33 % | +46.4 ± 1.6 | 528 |
| Golem | 26 % | 69 % | 25 % | +43.3 ± 0.5 | 6,834 |
| Thief | 11 % | 56 % | 15 % | +41.2 ± 0.8 | 3,365 |
| Banana | 11 % | 53 % | 13 % | +40.0 ± 0.4 | 17,186 |
| Eldritch Creature | 40 % | 61 % | 26 % | +35.5 ± 0.9 | 2,577 |
| Omelette | 12 % | 39 % | 6 % | +33.0 ± 0.6 | 5,049 |
| Moon | 35 % | 63 % | 31 % | +32.3 ± 0.6 | 6,831 |
| Piñata | 27 % | 68 % | 36 % | +31.4 ± 0.7 | 5,241 |
| Watermelon | 30 % | 51 % | 20 % | +31.0 ± 1.0 | 2,337 |
| Hex of Emptiness | 2 % | 35 % | 4 % | +31.7 ± 1.6 | 852 |
| Oyster | 4 % | 54 % | 25 % | +29.1 ± 0.4 | 15,499 |
| Hex of Thievery | 5 % | 63 % | 33 % | +29.2 ± 0.8 | 4,078 |
| Coconut | 30 % | 56 % | 28 % | +27.8 ± 0.5 | 9,830 |
| Comedian | 56 % | 76 % | 48 % | +27.0 ± 0.4 | 13,247 |
| Wolf | 14 % | 31 % | 6 % | +24.5 ± 0.3 | 17,318 |
| Farmer | 32 % | 54 % | 29 % | +25.1 ± 0.7 | 5,031 |
| Hex of Midas | 8 % | 44 % | 20 % | +24.1 ± 0.5 | 7,819 |
| Diamond | 62 % | 67 % | 45 % | +23.6 ± 0.5 | 14,375 |
| Frozen Fossil | 22 % | 54 % | 29 % | +25.0 ± 1.3 | 1,181 |
| Strawberry | 15 % | 34 % | 11 % | +22.8 ± 0.7 | 3,610 |
| Bar of Soap | 42 % | 59 % | 36 % | +22.7 ± 0.8 | 3,987 |
| Chemical Seven | 55 % | 79 % | 56 % | +22.7 ± 0.7 | 2,958 |
| Candy | 20 % | 49 % | 27 % | +21.6 ± 0.3 | 25,664 |
| King Midas | 13 % | 43 % | 21 % | +22.9 ± 1.0 | 2,032 |

**taken less**

| symbol | first time | again | same time, none owned | change | N |
|---|---|---|---|---|---|
| Geologist | 54 % | 16 % | 41 % | -24.7 ± 0.4 | 10,387 |
| Diver | 49 % | 12 % | 35 % | -23.0 ± 0.3 | 9,708 |
| Hooligan | 52 % | 13 % | 36 % | -22.3 ± 0.2 | 30,112 |
| Pirate | 42 % | 18 % | 33 % | -14.8 ± 1.0 | 1,473 |
| Miner | 40 % | 15 % | 24 % | -8.3 ± 0.2 | 40,769 |
| Mrs. Fruit | 31 % | 13 % | 21 % | -8.2 ± 0.4 | 5,750 |
| Magic Key | 40 % | 28 % | 34 % | -5.2 ± 0.8 | 3,203 |

## Pairs

How the pick rate of Y moves when X is owned. Each Y is listed once, with the X that moves it most. Games with X often have other cards in common, so X need not be the whole reason.

### Early (rents 25 to 100): taken more

| X owned | Y offered | without X | with X | change | N |
|---|---|---|---|---|---|
| Ricky the Banana | Banana | 2 % | 98 % | +96.3 ± 0.6 | 2,430 |
| Ricky the Banana | Banana Peel | 0 % | 90 % | +90.4 ± 0.6 | 2,177 |
| Toddler | Piñata | 9 % | 95 % | +85.4 ± 0.8 | 5,733 |
| Egg Carton | Egg | 10 % | 92 % | +82.5 ± 1.0 | 1,231 |
| Lucky Cat | Cat | 6 % | 85 % | +78.8 ± 0.8 | 1,870 |
| Rabbit | Shedding Season | 4 % | 81 % | +77.0 ± 1.1 | 836 |
| Cheese | Mouse | 6 % | 81 % | +75.0 ± 0.6 | 3,335 |
| Hooligan | Urn | 10 % | 84 % | +73.3 ± 0.8 | 2,809 |
| Sloth | Checkered Flag | 19 % | 94 % | +75.6 ± 2.0 | 430 |
| Fish Tank | Goldfish | 17 % | 91 % | +73.7 ± 1.3 | 898 |
| Mouse | Cheese | 9 % | 80 % | +71.0 ± 0.6 | 2,892 |
| Oswald the Monkey | Monkey | 22 % | 94 % | +72.3 ± 1.4 | 857 |
| Egg | Frying Pan | 17 % | 89 % | +71.3 ± 1.3 | 1,341 |
| Dwarven Anvil | Dwarf | 29 % | 99 % | +69.5 ± 1.1 | 2,047 |
| Miner | Golem | 11 % | 79 % | +68.4 ± 0.8 | 4,578 |

### Early (rents 25 to 100): taken less

| X owned | Y offered | without X | with X | change | N |
|---|---|---|---|---|---|
| Coin | Hex of Midas | 39 % | 1 % | -38.4 ± 1.1 | 17,559 |
| Hooligan | Grave Robber | 44 % | 7 % | -37.8 ± 1.7 | 898 |
| Lockpick | Key | 39 % | 3 % | -36.0 ± 1.6 | 920 |
| Pearl | Oyster | 32 % | 0 % | -31.9 ± 0.6 | 31,552 |
| Grave Robber | Hooligan | 90 % | 59 % | -31.0 ± 1.6 | 444 |
| Golem | Toddler | 59 % | 29 % | -29.9 ± 1.8 | 676 |
| Cat | Miner | 66 % | 33 % | -32.9 ± 3.4 | 31,021 |
| Coal | Hex of Destruction | 83 % | 59 % | -24.0 ± 0.7 | 6,245 |
| Safe | Lockbox | 31 % | 6 % | -24.6 ± 1.7 | 739 |
| Cherry | Peach | 61 % | 32 % | -29.3 ± 4.4 | 19,153 |

### Middle (150 to 375): taken more

| X owned | Y offered | without X | with X | change | N |
|---|---|---|---|---|---|
| Diver | Oyster | 2 % | 91 % | +88.8 ± 0.5 | 2,579 |
| Fertilizer Essence | Seed | 4 % | 94 % | +89.4 ± 1.4 | 222 |
| Ricky the Banana | Banana | 1 % | 86 % | +84.5 ± 0.4 | 9,442 |
| Fish Tank | Goldfish | 4 % | 88 % | +83.2 ± 0.4 | 5,834 |
| General Zaroff | Billionaire | 5 % | 88 % | +83.5 ± 0.7 | 1,498 |
| Egg Carton | Egg | 7 % | 90 % | +82.6 ± 0.5 | 6,573 |
| Diver | Pufferfish | 3 % | 85 % | +81.7 ± 0.6 | 2,077 |
| Birdhouse Essence | Owl | 1 % | 79 % | +78.4 ± 0.6 | 366 |
| Ricky the Banana | Ricky the Banana Essence | 4 % | 82 % | +78.0 ± 1.3 | 884 |
| Eldritch Creature | Cultist | 6 % | 81 % | +75.8 ± 0.8 | 1,180 |
| Diver | Sand Dollar | 3 % | 78 % | +74.8 ± 0.6 | 2,071 |
| Golden Carrot | Rabbit | 16 % | 95 % | +78.4 ± 2.5 | 227 |
| Monkey | Coconut | 10 % | 84 % | +74.1 ± 0.5 | 13,271 |
| Geologist | Golem | 20 % | 95 % | +75.1 ± 1.0 | 1,992 |
| Pirate | Anchor | 5 % | 80 % | +74.6 ± 0.9 | 1,004 |

### Middle (150 to 375): taken less

| X owned | Y offered | without X | with X | change | N |
|---|---|---|---|---|---|
| Geologist | General Zaroff | 61 % | 8 % | -54.0 ± 2.4 | 450 |
| Egg Carton | Frying Pan Essence | 57 % | 5 % | -51.9 ± 2.1 | 625 |
| Triple Coins | Coin on a String | 73 % | 23 % | -50.1 ± 2.3 | 410 |
| Frozen Pizza Essence | Void Fruit | 47 % | 6 % | -41.0 ± 1.9 | 663 |
| Hooligan | Grave Robber | 50 % | 12 % | -37.5 ± 0.9 | 4,530 |
| Coin on a String | Triple Coins | 50 % | 10 % | -39.8 ± 2.2 | 514 |
| Barrel of Dwarves Essence | Wine | 57 % | 17 % | -39.7 ± 2.6 | 328 |
| Capsule Machine Essence | Wealthy Capsule | 47 % | 8 % | -38.9 ± 2.3 | 439 |
| Frozen Pizza Essence | Void Creature | 48 % | 10 % | -38.1 ± 2.0 | 633 |
| Compost Heap | Coal | 49 % | 12 % | -37.4 ± 1.7 | 872 |

### Late (from 450): taken more

| X owned | Y offered | without X | with X | change | N |
|---|---|---|---|---|---|
| Copycat | Cat | 11 % | 81 % | +69.7 ± 0.7 | 1,780 |
| Diver | Jellyfish | 10 % | 78 % | +67.7 ± 0.4 | 12,823 |
| General Zaroff | Billionaire | 17 % | 80 % | +63.1 ± 0.5 | 7,988 |
| General Zaroff | Thief | 9 % | 68 % | +59.0 ± 0.4 | 7,981 |
| Monkey | Coconut | 15 % | 72 % | +57.6 ± 0.4 | 21,684 |
| Diver | Pufferfish | 4 % | 60 % | +55.9 ± 0.3 | 12,770 |
| Egg Carton | Egg | 11 % | 66 % | +54.7 ± 0.4 | 12,483 |
| Fish Tank | Goldfish | 14 % | 67 % | +53.8 ± 0.4 | 12,611 |
| Golden Carrot | Rabbit | 9 % | 64 % | +54.2 ± 0.7 | 2,102 |
| Time Machine Essence | Coal | 20 % | 73 % | +53.5 ± 0.7 | 3,142 |
| Ricky the Banana Essence | Banana | 17 % | 71 % | +54.5 ± 1.3 | 809 |
| Dwarf | Wine | 18 % | 70 % | +51.8 ± 0.4 | 27,563 |
| General Zaroff | Bounty Hunter | 10 % | 61 % | +51.6 ± 0.4 | 9,422 |
| Geologist | Ore | 18 % | 69 % | +51.4 ± 0.4 | 15,728 |
| Honey | Bear | 6 % | 57 % | +51.0 ± 0.4 | 5,380 |

### Late (from 450): taken less

| X owned | Y offered | without X | with X | change | N |
|---|---|---|---|---|---|
| Frozen Pizza Essence | Void Stone | 50 % | 8 % | -41.6 ± 1.4 | 1,268 |
| Frozen Pizza Essence | Wealthy Capsule | 50 % | 10 % | -39.9 ± 1.4 | 1,152 |
| Frozen Pizza Essence | Void Fruit | 45 % | 5 % | -39.1 ± 1.4 | 1,276 |
| Frozen Pizza Essence | Void Creature | 46 % | 9 % | -37.5 ± 1.4 | 1,159 |
| Frozen Pizza Essence | Time Capsule | 41 % | 6 % | -34.5 ± 1.4 | 1,182 |
| Magpie | Frozen Pizza Essence | 47 % | 12 % | -34.8 ± 2.3 | 518 |
| Instant Ramen Essence | Yellow Pepper | 40 % | 6 % | -34.2 ± 2.1 | 499 |
| Barrel of Dwarves Essence | Wine | 38 % | 6 % | -31.6 ± 1.3 | 1,421 |
| Magpie | Very Big Symbol Bomb Essence | 64 % | 30 % | -33.5 ± 2.3 | 526 |
| Instant Ramen Essence | Horseshoe | 46 % | 14 % | -32.5 ± 1.9 | 632 |

## Different situations, different picks

| situation | games | won in the end | lost within three rents |
|---|---|---|---|
| chance to lose within the next three rents above 20 % | 10,143 | 42.9 ± 0.7 % | 47.5 ± 0.6 % |
| estimated win chance below 50 % | 7,133 | 31.1 ± 0.7 % | 59.1 ± 0.7 % |
| estimated win chance below 80 % | 19,442 | 60.8 ± 0.5 % | 27.0 ± 0.4 % |
| income too low: less than 70 % of what each spin must bring | 33,550 | 84.6 ± 0.3 % | 11.7 ± 0.3 % |
| coins plus present income do not cover the next rent | 93,572 | 89.7 ± 0.2 % | 6.7 ± 0.1 % |
| coins below a quarter of the rent | 100,000 | 93.0 ± 0.1 % | 3.8 ± 0.1 % |
| coins above three times the rent | 60,978 | 100.0 ± 0.0 % | 0.0 ± 0.0 % |
| fewer than 20 symbols | 91,601 | 98.5 ± 0.0 % | 0.7 ± 0.0 % |
| 20 to 30 symbols | 99,958 | 97.5 ± 0.0 % | 1.2 ± 0.0 % |
| more than 30 symbols | 31,247 | 96.3 ± 0.2 % | 2.4 ± 0.1 % |
| more than 40 symbols | 6,918 | 96.7 ± 0.3 % | 2.4 ± 0.2 % |
| last two spins before a rent | 100,000 | 97.2 ± 0.0 % | 0.9 ± 0.0 % |
| during the landlord fight | 96,690 | 99.6 ± 0.0 % | 0.4 ± 0.0 % |
| last rent before the landlord fight | 96,777 | 99.3 ± 0.0 % | 0.7 ± 0.0 % |
| no reroll token | 100,000 | 97.0 ± 0.1 % | 1.2 ± 0.0 % |
| 5 or more reroll tokens | 18,630 | 99.3 ± 0.1 % | 0.3 ± 0.0 % |
| no removal token | 100,000 | 97.4 ± 0.0 % | 1.0 ± 0.0 % |
| 5 or more removal tokens | 6,251 | 98.9 ± 0.2 % | 0.6 ± 0.1 % |
| fine print number 8 active | 73,882 | 99.8 ± 0.0 % | 0.2 ± 0.0 % |
| fine print number 10 active | 55,685 | 99.9 ± 0.0 % | 0.1 ± 0.0 % |
| fine print number 11 active | 55,650 | 99.8 ± 0.0 % | 0.2 ± 0.0 % |
| fine print number 13 active | 71,838 | 99.8 ± 0.0 % | 0.2 ± 0.0 % |
| fine print number 15 active | 58,272 | 99.8 ± 0.0 % | 0.2 ± 0.0 % |
| fine print number 19 active | 67,905 | 99.8 ± 0.0 % | 0.2 ± 0.0 % |
| fine print number 23 active | 96,250 | 99.8 ± 0.0 % | 0.2 ± 0.0 % |
| fine print number 24 active | 96,250 | 99.8 ± 0.0 % | 0.2 ± 0.0 % |
| fine print number 27 active | 76,278 | 99.8 ± 0.0 % | 0.2 ± 0.0 % |
| fine print number 30 active | 96,227 | 99.8 ± 0.0 % | 0.2 ± 0.0 % |
| fine print number 33 active | 58,351 | 100.0 ± 0.0 % | 0.0 ± 0.0 % |
| fine print number 36 active | 46,506 | 99.9 ± 0.0 % | 0.1 ± 0.0 % |

In brackets: pick rate otherwise → in this situation, in %.

| situation | taken more | taken less | skips, rerolls |
|---|---|---|---|
| chance to lose within the next three rents above 20 % | Midas Bomb (37 → 84), Hex of Destruction (8 → 47), Tomb (35 → 68), General Zaroff (37 → 70), Zaroff's Contract (32 → 65), Watermelon (34 → 64), Highlander (47 → 77) | Essence Capsule (81 → 37), Comfy Pillow (31 → 0), Coal (33 → 2), Cardboard Box (80 → 49), Comfy Pillow Essence (21 → 0), Piggy Bank Essence (41 → 16), Rusty Gear (84 → 62) | skip a symbol offer (32 → 26), reroll a symbol offer (17 → 25), skip an item offer (5 → 3) |
| estimated win chance below 50 % | Hex of Destruction (8 → 50), General Zaroff (35 → 75), Zaroff's Contract (31 → 68), Tomb (35 → 70), Witch (25 → 51), Golden Egg (20 → 46), Tedium Capsule (21 → 45) | Essence Capsule (83 → 33), Comfy Pillow (32 → 0), Coal (33 → 2), Cardboard Box (80 → 44), Rusty Gear (85 → 59), Removal Capsule (84 → 65), Hustling Capsule (57 → 39) | skip a symbol offer (32 → 27), reroll a symbol offer (15 → 27), skip an item offer (6 → 3) |
| estimated win chance below 80 % | Devil's Deal Essence (28 → 71), Hex of Destruction (11 → 50), Midas Bomb (37 → 78), Tomb (39 → 74), Shattered Mirror Essence (7 → 43), General Zaroff (37 → 69), Golden Egg (24 → 53) | Coal (43 → 5), Essence Capsule (83 → 50), Comfy Pillow (25 → 0), Cardboard Box (82 → 57), Dishwasher Essence (78 → 53), Cleaning Rag Essence (79 → 54), Amethyst (32 → 14) | skip a symbol offer (30 → 26), reroll a symbol offer (12 → 17) |
| income too low: less than 70 % of what each spin must bring | General Zaroff (48 → 79), Tomb (54 → 77), Mine (40 → 63), Miner (22 → 36), Three-Sided Die (24 → 37), Golden Egg (43 → 59), Hex of Tedium (9 → 21) | Essence Capsule (53 → 16), Hustling Capsule (62 → 27), Coal (58 → 27), Removal Capsule (55 → 33), Cardboard Box (84 → 59), Item Capsule (52 → 33), Bronze Arrow (61 → 42) | skip a symbol offer (19 → 14), reroll a symbol offer (11 → 18) |
| coins plus present income do not cover the next rent | Coffee (34 → 65), General Zaroff (41 → 67), Tomb (45 → 67), Devil's Deal Essence (28 → 50), Midas Bomb (36 → 58), Shattered Mirror Essence (7 → 27), Golden Egg (29 → 45) | Essence Capsule (78 → 38), Piggy Bank Essence (44 → 18), Coal (59 → 34), Dishwasher Essence (83 → 62), Hustling Capsule (64 → 48), Cardboard Box (85 → 68), Dishwasher (84 → 64) | skip a symbol offer (22 → 17), reroll a symbol offer (15 → 19) |
| coins below a quarter of the rent | Coffee (31 → 62), General Zaroff (34 → 57), Tomb (35 → 54), Devil's Deal Essence (26 → 46), Shattered Mirror Essence (6 → 22), Four-leaf Clover Essence (52 → 67), Eldritch Creature (65 → 80) | Essence Capsule (75 → 39), Piggy Bank Essence (42 → 23), Comfy Pillow (26 → 9), Reroll Capsule (50 → 33), Dishwasher Essence (82 → 65), Hustling Capsule (60 → 44), Removal Capsule (69 → 53) | skip a symbol offer (16 → 13), reroll a symbol offer (23 → 26) |
| coins above three times the rent | Comfy Pillow Essence (41 → 84), Holy Water Essence (4 → 47), Comfy Pillow (56 → 94), Conveyor Belt Essence (1 → 41), Guillotine (6 → 41), 5th Ace (6 → 40), Lucky Cat Essence (10 → 40) | Void Portal (78 → 19), Bowling Ball (63 → 7), Anthropology Degree (70 → 17), Green Pepper (64 → 15), Horseshoe (54 → 7), Oil Can (79 → 32), Lemon Essence (69 → 24) | skip a symbol offer (39 → 36), reroll a symbol offer (24 → 31), skip an item offer (7 → 23) |
| fewer than 20 symbols | Bronze Arrow (56 → 79), Light Bulb (36 → 54), Coal (26 → 44), Jellyfish (20 → 37), Diamond (63 → 78), Adoption Papers (31 → 45), Target (21 → 33) | Midas Bomb (53 → 14), General Zaroff (43 → 27), Removal Capsule (87 → 73), Zaroff's Contract (38 → 23), Geologist (54 → 43), Lint Roller (18 → 7), Yellow Pepper (59 → 48) | skip a symbol offer (35 → 23), reroll a symbol offer (12 → 17) |
| 20 to 30 symbols | Midas Bomb (33 → 51), Removal Capsule (75 → 87), General Zaroff (33 → 41), Buffing Capsule (58 → 64), Lint Roller Essence (21 → 29), Small Symbol Bomb Essence (51 → 58), Cardboard Box Essence (72 → 79) | Bronze Arrow (70 → 55), Coal (38 → 24), Light Bulb (50 → 37), Jellyfish (32 → 20), Big Ore (34 → 24), Highlander (49 → 39), Dog (23 → 15) | skip a symbol offer (26 → 35), reroll a symbol offer (17 → 14) |
| more than 30 symbols | Midas Bomb (47 → 87), Geologist (33 → 56), Mine (33 → 54), Kyle the Kernite Essence (37 → 61), Purple Pepper (45 → 64), Kyle the Kernite (34 → 52), Piggy Bank Essence (22 → 41) | Bronze Arrow (53 → 34), Beastmaster (45 → 25), Comedian (55 → 41), Moon (26 → 13), Quantum Symbol Bomb (71 → 57), Diamond (56 → 42), Adoption Papers (43 → 30) | skip a symbol offer (34 → 36), reroll a symbol offer (22 → 19) |
| more than 40 symbols | Midas Bomb (60 → 87), Purple Pepper (46 → 70), Geologist (27 → 48), King Midas (9 → 29), Big Ore (28 → 45), Mine (34 → 52), Egg Carton (11 → 31) | Bronze Arrow (46 → 26), Comedian (49 → 28), Beastmaster (40 → 20), Wildcard (81 → 60), Adoption Papers (47 → 28), Diamond (48 → 31), Dame (47 → 31) | skip a symbol offer (34 → 37), reroll a symbol offer (28 → 23) |
| during the landlord fight | Bee (6 → 62), Swear Jar Essence (1 → 55), Conveyor Belt Essence (4 → 58), Snail (6 → 57), Turtle (6 → 54), Spades (5 → 53), Mouse (5 → 53) | Swapping Device Essence (94 → 5), Oil Can Essence (91 → 8), Telescope (96 → 12), Coffee Essence (88 → 8), Quiver (91 → 10), Telescope Essence (89 → 12), Golden Arrow (87 → 11) | skip a symbol offer (35 → 23), reroll a symbol offer (27 → 14), skip an item offer (9 → 34) |
| last rent before the landlord fight | Midas Bomb (44 → 74), Coffee (30 → 58), General Zaroff (26 → 49), Crow (1 → 20), Comfy Pillow (50 → 66), Three-Sided Die (3 → 18), Bee (1 → 16) | Essence Capsule (83 → 7), Dishwasher Essence (61 → 8), Dishwasher (70 → 26), Item Capsule (47 → 12), Reroll Capsule (70 → 38), Lucky Capsule (45 → 13), Hustling Capsule (38 → 6) | skip a symbol offer (37 → 31), reroll a symbol offer (21 → 45) |
| no reroll token | Spirit (15 → 42), Magic Key (31 → 47), Treasure Chest (30 → 43), Robin Hood (28 → 39), Joker (11 → 21), Bartender (17 → 27), Martini (10 → 20) | Piggy Bank Essence (31 → 23), Shrine (46 → 40), Eldritch Creature (45 → 40) | skip a symbol offer (27 → 38) |
| 5 or more reroll tokens | Lime Pepper (24 → 33), Checkered Flag Essence (41 → 48) | Treasure Chest (31 → 14), Beastmaster (49 → 31), Tomb (31 → 15), Magic Key (35 → 21), Robin Hood (30 → 17), Spirit (19 → 6), Chef (41 → 27) | skip a symbol offer (33 → 19), reroll a symbol offer (15 → 33) |
| no removal token | Removal Capsule (74 → 88), Midas Bomb (35 → 49), Small Symbol Bomb Essence (45 → 57), Big Symbol Bomb Essence (67 → 79), Buffing Capsule (57 → 65), Void Stone (46 → 54), Wealthy Capsule (48 → 56) | Dove (43 → 29), Compost Heap Essence (56 → 41), Bronze Arrow (71 → 59), Frozen Fossil (30 → 18), Jellyfish (32 → 21), Eldritch Creature (53 → 42), Fruit Basket Essence (52 → 40) | skip a symbol offer (24 → 35), reroll a symbol offer (15 → 10) |
| 5 or more removal tokens | Bronze Arrow (54 → 76), Jellyfish (20 → 37), Dove (15 → 31), Sand Dollar (12 → 27), Dog (14 → 28), Pufferfish (11 → 25), Comedian (56 → 70) | Removal Capsule (83 → 56), General Zaroff (37 → 26), Hustling Capsule (41 → 33), Lint Roller (20 → 12), Void Fruit (44 → 38), Void Stone (47 → 41), Diver (39 → 34) | skip a symbol offer (32 → 23) |
| fine print number 8 active | Hex of Midas (37 → 42) | – | – |
| fine print number 10 active | Treasure Chest (40 → 51), Safe (23 → 31), Lockbox (24 → 29) | Key (43 → 33), Magic Key (22 → 14) | – |
| fine print number 11 active | Urn (38 → 45) | – | – |
| fine print number 13 active | Oyster (32 → 37), Barrel of Dwarves (65 → 71) | – | skip a symbol offer (26 → 24) |
| fine print number 15 active | Golem (23 → 32), Big Ore (33 → 39) | Miner (34 → 21) | – |
| fine print number 19 active | Barrel of Dwarves (65 → 71) | Oyster (36 → 31) | – |
| fine print number 23 active | – | Rain (48 → 42) | – |
| fine print number 24 active | Card Shark (22 → 29), Dove (26 → 33), Chicken (28 → 35), Sun (19 → 24), Amethyst (38 → 43) | – | reroll a symbol offer (9 → 15) |
| fine print number 27 active | – | Light Bulb (40 → 34) | – |
| fine print number 30 active | Anchor (33 → 48), Pearl (21 → 34), Clubs (34 → 49), Sloth (22 → 36), Owl (26 → 39), Peach (23 → 37), Bear (30 → 44) | – | skip a symbol offer (21 → 29), reroll a symbol offer (7 → 11) |
| fine print number 33 active | Hearts (47 → 56), Clubs (39 → 48), Diamonds (20 → 27), Hex of Midas (37 → 44), Removal Capsule (49 → 55), Jellyfish (35 → 42), Piñata (55 → 62) | Wealthy Capsule (34 → 27), Void Stone (27 → 21), Silver Arrow (41 → 36), Golden Arrow (13 → 7), Beastmaster (54 → 49), Rusty Gear (47 → 42) | skip an item offer (36 → 39) |
| fine print number 36 active | – | Removal Capsule (44 → 37) | – |

## Extreme states

### Games that are won more or less often than expected

The expected rate comes from games at the same stage with similar coins. Each feature is listed at the stage where it stands out most.

| owned | rent due | N | won | expected | difference |
|---|---|---|---|---|---|
| Credit Card Essence | 225 | 233 | 100.0 % | 96.0 % | +4.0 ± 0.4 |
| Geologist | 150 | 968 | 100.0 % | 96.2 % | +3.8 ± 0.1 |
| Coal ≥3 | 225 | 2,969 | 99.2 % | 95.4 % | +3.8 ± 0.2 |
| Diver | 150 | 924 | 99.9 % | 96.2 % | +3.7 ± 0.1 |
| Oyster | 225 | 559 | 99.6 % | 96.5 % | +3.2 ± 0.3 |
| Beehive | 150 | 908 | 99.5 % | 96.4 % | +3.1 ± 0.2 |
| Dove | 150 | 1,010 | 99.1 % | 96.1 % | +3.0 ± 0.3 |
| Recycling | 375 | 385 | 99.7 % | 96.7 % | +3.0 ± 0.3 |
| Lucky Carrot | 225 | 325 | 99.4 % | 96.3 % | +3.0 ± 0.4 |
| Mrs. Fruit | 150 | 918 | 99.0 % | 96.1 % | +2.9 ± 0.3 |
| Wine ≥3 | 300 | 806 | 99.4 % | 96.5 % | +2.9 ± 0.3 |
| Coal ≥2 | 450 | 8,989 | 99.6 % | 96.7 % | +2.9 ± 0.1 |
| Banana ≥3 | 300 | 596 | 99.7 % | 96.9 % | +2.7 ± 0.2 |
| Omelette ≥2 | 150 | 431 | 99.5 % | 96.9 % | +2.6 ± 0.3 |
| Diamond ≥2 | 300 | 7,073 | 99.5 % | 96.9 % | +2.6 ± 0.1 |
| Wine ≥2 | 150 | 1,281 | 98.8 % | 96.2 % | +2.6 ± 0.3 |
| Diamond | 225 | 11,841 | 98.5 % | 95.9 % | +2.6 ± 0.1 |
| Silver Arrow | 150 | 895 | 98.8 % | 96.2 % | +2.5 ± 0.4 |
| Instant Ramen | 375 | 1,070 | 99.4 % | 96.9 % | +2.5 ± 0.2 |
| Piggy Bank | 300 | 4,114 | 97.1 % | 94.7 % | +2.5 ± 0.3 |
| Pirate | 300 | 1,575 | 99.0 % | 96.6 % | +2.5 ± 0.2 |
| Swapping Device | 300 | 738 | 99.5 % | 97.0 % | +2.4 ± 0.3 |
| Golden Arrow | 300 | 1,700 | 99.2 % | 96.9 % | +2.3 ± 0.2 |
| General Zaroff | 150 | 892 | 99.2 % | 96.9 % | +2.3 ± 0.3 |
| Golden Carrot | 375 | 373 | 100.0 % | 97.7 % | +2.3 ± 0.3 |
| Booster Pack Essence | 300 | 2,740 | 98.2 % | 96.0 % | +2.2 ± 0.3 |
| Comedian | 225 | 1,993 | 99.0 % | 96.8 % | +2.2 ± 0.2 |
| Compost Heap Essence | 300 | 1,560 | 97.6 % | 95.4 % | +2.2 ± 0.4 |
| Diamond ≥3 | 300 | 641 | 99.8 % | 97.7 % | +2.2 ± 0.2 |
| Highlander | 300 | 1,531 | 99.0 % | 96.9 % | +2.0 ± 0.3 |
| Tomb | 225 | 1,328 | 98.3 % | 96.3 % | +2.0 ± 0.4 |
| Banana ≥2 | 225 | 1,382 | 98.7 % | 96.7 % | +2.0 ± 0.3 |
| Eldritch Creature | 375 | 4,200 | 99.1 % | 97.1 % | +2.0 ± 0.1 |
| Honey ≥2 | 300 | 626 | 99.0 % | 97.1 % | +2.0 ± 0.4 |
| Coal | 450 | 28,716 | 99.0 % | 97.1 % | +1.9 ± 0.1 |
| Very Big Symbol Bomb Essence | 300 | 2,352 | 98.0 % | 96.0 % | +1.9 ± 0.3 |
| Golden Egg | 150 | 1,958 | 98.5 % | 96.6 % | +1.9 ± 0.3 |
| Rabbit Fluff ≥5 | 375 | 1,224 | 99.0 % | 97.1 % | +1.9 ± 0.3 |
| 5 or more reroll tokens | 375 | 2,285 | 99.2 % | 97.3 % | +1.9 ± 0.2 |
| Void Portal | 375 | 1,064 | 98.9 % | 97.0 % | +1.9 ± 0.3 |
| Swapping Device Essence | 300 | 2,870 | 99.3 % | 97.4 % | +1.9 ± 0.2 |
| Five-Sided Die ≥2 | 150 | 1,036 | 98.4 % | 96.5 % | +1.8 ± 0.4 |
| Diver ≥2 | 600 | 604 | 100.0 % | 98.2 % | +1.8 ± 0.2 |
| Green Pepper | 150 | 11,024 | 98.3 % | 96.5 % | +1.8 ± 0.1 |
| Devil's Deal | 600 | 2,428 | 99.0 % | 97.2 % | +1.8 ± 0.2 |
| Cleaning Rag | 225 | 2,753 | 98.2 % | 96.5 % | +1.8 ± 0.3 |
| Wildcard | 375 | 3,850 | 99.1 % | 97.3 % | +1.7 ± 0.2 |
| Frozen Fossil | 300 | 1,750 | 97.8 % | 96.1 % | +1.6 ± 0.4 |
| Rabbit Fluff ≥3 | 300 | 2,419 | 98.1 % | 96.4 % | +1.6 ± 0.3 |
| Rabbit ≥3 | 375 | 759 | 98.5 % | 96.9 % | +1.6 ± 0.4 |
| Cleaning Rag Essence | 450 | 2,535 | 98.2 % | 96.5 % | +1.6 ± 0.3 |
| Moon | 150 | 917 | 97.8 % | 96.2 % | +1.6 ± 0.5 |
| Wolf ≥3 | 225 | 1,360 | 98.5 % | 96.9 % | +1.6 ± 0.3 |
| Honey | 225 | 2,283 | 98.0 % | 96.5 % | +1.6 ± 0.3 |
| Dishwasher Essence | 375 | 2,846 | 98.3 % | 96.8 % | +1.5 ± 0.2 |
| Triple Coins | 225 | 2,609 | 98.1 % | 96.5 % | +1.5 ± 0.3 |
| Fruit Basket | 225 | 2,554 | 98.0 % | 96.4 % | +1.5 ± 0.3 |
| Instant Ramen Essence | 600 | 1,296 | 99.5 % | 97.9 % | +1.5 ± 0.2 |
| Omelette ≥3 | 375 | 1,069 | 99.7 % | 98.3 % | +1.5 ± 0.2 |
| Anthropology Degree | 375 | 1,083 | 98.8 % | 97.4 % | +1.4 ± 0.3 |
| Cow | 150 | 953 | 97.9 % | 96.5 % | +1.4 ± 0.5 |
| Oil Can | 375 | 906 | 98.7 % | 97.3 % | +1.4 ± 0.4 |
| Rabbit ≥2 | 225 | 2,438 | 97.4 % | 96.0 % | +1.4 ± 0.3 |
| Rabbit Fluff ≥2 | 225 | 4,299 | 97.6 % | 96.2 % | +1.4 ± 0.2 |
| Piggy Bank Essence | 600 | 2,144 | 98.4 % | 97.0 % | +1.4 ± 0.3 |
| Omelette | 225 | 3,038 | 98.0 % | 96.6 % | +1.4 ± 0.3 |
| Robin Hood | 375 | 3,686 | 98.4 % | 97.1 % | +1.3 ± 0.2 |
| Black Cat | 225 | 2,531 | 97.9 % | 96.6 % | +1.3 ± 0.3 |
| Comfy Pillow | 450 | 1,220 | 99.8 % | 98.5 % | +1.3 ± 0.1 |
| Spirit ≥2 | 150 | 1,268 | 98.5 % | 97.2 % | +1.3 ± 0.3 |
| Matryoshka Doll 3 | 150 | 5,551 | 97.3 % | 96.0 % | +1.3 ± 0.2 |
| Mega Chest | 450 | 3,572 | 98.5 % | 97.2 % | +1.3 ± 0.2 |
| Farmer | 300 | 2,535 | 97.7 % | 96.4 % | +1.2 ± 0.3 |
| Beastmaster | 300 | 3,041 | 97.9 % | 96.7 % | +1.2 ± 0.3 |
| Eldritch Creature ≥2 | 600 | 1,299 | 99.8 % | 98.6 % | +1.2 ± 0.1 |
| Lemon Essence | 300 | 2,401 | 97.8 % | 96.7 % | +1.2 ± 0.3 |
| Watermelon ≥2 | 375 | 2,186 | 98.9 % | 97.8 % | +1.1 ± 0.2 |
| Swear Jar | 300 | 7,832 | 96.0 % | 94.9 % | +1.1 ± 0.2 |
| Hex of Midas | 300 | 1,927 | 97.7 % | 96.6 % | +1.1 ± 0.3 |
| Matryoshka Doll 4 | 225 | 4,987 | 97.2 % | 96.2 % | +1.1 ± 0.2 |
| Hooligan | 150 | 15,723 | 97.5 % | 96.4 % | +1.1 ± 0.1 |
| Ruby | 225 | 2,059 | 97.6 % | 96.6 % | +1.0 ± 0.3 |
| Dove ≥2 | 600 | 737 | 99.3 % | 98.3 % | +1.0 ± 0.3 |
| Wine | 150 | 14,351 | 97.2 % | 96.2 % | +1.0 ± 0.1 |
| Pear | 450 | 3,191 | 98.4 % | 97.4 % | +1.0 ± 0.2 |
| Cardboard Box | 450 | 10,107 | 98.0 % | 97.1 % | +0.9 ± 0.1 |
| Watermelon | 375 | 5,107 | 98.3 % | 97.4 % | +0.9 ± 0.2 |
| 12 or fewer different symbols | 375 | 4,614 | 98.8 % | 98.0 % | +0.9 ± 0.2 |
| Ricky the Banana | 150 | 9,326 | 97.1 % | 96.2 % | +0.9 ± 0.2 |
| Five-Sided Die | 150 | 15,518 | 97.2 % | 96.4 % | +0.9 ± 0.1 |
| Rabbit | 150 | 15,015 | 96.8 % | 96.0 % | +0.8 ± 0.1 |
| Yellow Pepper | 150 | 8,469 | 96.8 % | 96.0 % | +0.8 ± 0.2 |
| Rabbit Fluff | 150 | 16,397 | 96.9 % | 96.2 % | +0.7 ± 0.1 |
| fewer than 20 symbols | 450 | 23,922 | 98.4 % | 97.7 % | +0.7 ± 0.1 |
| Barrel of Dwarves | 450 | 3,920 | 97.9 % | 97.2 % | +0.7 ± 0.2 |
| Banana | 225 | 6,526 | 97.0 % | 96.3 % | +0.7 ± 0.2 |
| Amethyst | 450 | 8,280 | 98.3 % | 97.6 % | +0.7 ± 0.1 |
| Matryoshka Doll 2 | 150 | 7,117 | 96.5 % | 95.9 % | +0.7 ± 0.2 |
| Telescope | 650 | 1,749 | 99.5 % | 99.0 % | +0.5 ± 0.2 |
| Bronze Arrow ≥2 | 450 | 12,921 | 98.1 % | 97.6 % | +0.5 ± 0.1 |
| Matryoshka Doll 5 | 375 | 9,844 | 97.6 % | 97.1 % | +0.5 ± 0.2 |
| Treasure Map | 650 | 6,853 | 99.1 % | 98.6 % | +0.4 ± 0.1 |
| Cherry | 450 | 38,352 | 98.0 % | 97.6 % | +0.4 ± 0.1 |
| Bronze Arrow | 375 | 39,225 | 97.4 % | 97.0 % | +0.4 ± 0.1 |
| no removal token | 225 | 50,241 | 96.5 % | 96.3 % | +0.3 ± 0.1 |
| 20 to 30 symbols | 650 | 76,864 | 98.7 % | 98.4 % | +0.3 ± 0.0 |
| Rusty Gear | 700 | 18,155 | 99.6 % | 99.4 % | +0.2 ± 0.0 |
| Cat | 450 | 67,505 | 96.8 % | 97.1 % | -0.3 ± 0.1 |
| Dwarf | 450 | 36,651 | 96.9 % | 97.2 % | -0.3 ± 0.1 |
| Dwarf ≥2 | 700 | 10,362 | 98.9 % | 99.3 % | -0.3 ± 0.1 |
| Pearl | 600 | 54,043 | 97.3 % | 97.7 % | -0.4 ± 0.1 |
| Anchor | 650 | 16,567 | 97.7 % | 98.2 % | -0.5 ± 0.1 |
| Flower | 225 | 44,005 | 95.8 % | 96.3 % | -0.5 ± 0.1 |
| Three-Sided Die | 600 | 33,563 | 96.8 % | 97.3 % | -0.5 ± 0.1 |
| Monkey | 225 | 25,375 | 95.7 % | 96.3 % | -0.6 ± 0.1 |
| Lockbox | 225 | 12,543 | 95.4 % | 96.0 % | -0.6 ± 0.2 |
| Sloth | 600 | 7,756 | 96.6 % | 97.2 % | -0.6 ± 0.2 |
| Spirit | 450 | 13,330 | 96.9 % | 97.6 % | -0.7 ± 0.1 |
| Goldfish | 300 | 16,297 | 95.6 % | 96.3 % | -0.7 ± 0.2 |
| Bear | 300 | 12,043 | 95.5 % | 96.2 % | -0.7 ± 0.2 |
| Peach | 300 | 9,165 | 95.5 % | 96.2 % | -0.7 ± 0.2 |
| Checkered Flag | 375 | 6,285 | 96.1 % | 96.8 % | -0.8 ± 0.2 |
| Hex of Draining | 600 | 14,953 | 96.3 % | 97.0 % | -0.8 ± 0.2 |
| Ninja | 375 | 8,318 | 95.8 % | 96.6 % | -0.8 ± 0.2 |
| Peach ≥2 | 700 | 2,558 | 98.2 % | 99.0 % | -0.8 ± 0.3 |
| Target | 450 | 14,625 | 95.9 % | 96.7 % | -0.8 ± 0.2 |
| Shiny Pebble | 300 | 34,070 | 95.7 % | 96.5 % | -0.9 ± 0.1 |
| Dud ≥3 | 600 | 26,987 | 96.6 % | 97.5 % | -0.9 ± 0.1 |
| Pufferfish | 300 | 8,676 | 95.2 % | 96.1 % | -0.9 ± 0.2 |
| Miner | 450 | 30,458 | 96.0 % | 96.9 % | -0.9 ± 0.1 |
| Witch | 600 | 4,946 | 96.1 % | 97.0 % | -0.9 ± 0.3 |
| Bubble | 300 | 8,052 | 95.3 % | 96.2 % | -1.0 ± 0.2 |
| Orange | 225 | 10,269 | 95.1 % | 96.1 % | -1.0 ± 0.2 |
| Bounty Hunter | 225 | 11,825 | 95.2 % | 96.2 % | -1.0 ± 0.2 |
| Milk | 450 | 5,238 | 95.5 % | 96.5 % | -1.0 ± 0.3 |
| Gray Pepper | 375 | 7,470 | 95.7 % | 96.7 % | -1.0 ± 0.2 |
| Big Urn | 650 | 8,358 | 96.8 % | 97.8 % | -1.0 ± 0.2 |
| Urn | 150 | 11,409 | 95.0 % | 96.0 % | -1.1 ± 0.2 |
| Chicken | 375 | 12,669 | 95.6 % | 96.7 % | -1.1 ± 0.2 |
| Crab | 150 | 5,331 | 95.0 % | 96.2 % | -1.1 ± 0.3 |
| Card Shark | 600 | 2,931 | 95.7 % | 96.9 % | -1.1 ± 0.4 |
| Three-Sided Die ≥2 | 650 | 3,588 | 96.8 % | 98.0 % | -1.1 ± 0.3 |
| Sapphire | 450 | 22,921 | 96.1 % | 97.2 % | -1.2 ± 0.1 |
| Anchor ≥2 | 225 | 4,505 | 95.1 % | 96.2 % | -1.2 ± 0.3 |
| Candy | 450 | 7,364 | 96.1 % | 97.2 % | -1.2 ± 0.2 |
| Beer | 300 | 9,219 | 94.8 % | 96.0 % | -1.2 ± 0.2 |
| Ore | 300 | 16,153 | 95.0 % | 96.4 % | -1.3 ± 0.2 |
| Chicken ≥2 | 600 | 5,573 | 96.1 % | 97.5 % | -1.4 ± 0.3 |
| Shiny Pebble ≥2 | 450 | 15,816 | 96.0 % | 97.5 % | -1.5 ± 0.2 |
| Ritual Candle | 450 | 3,805 | 95.3 % | 96.8 % | -1.5 ± 0.3 |
| Watering Can | 300 | 3,104 | 94.8 % | 96.2 % | -1.5 ± 0.4 |
| Orange ≥2 | 450 | 1,851 | 95.8 % | 97.4 % | -1.5 ± 0.5 |
| Bear ≥2 | 650 | 1,588 | 96.5 % | 98.0 % | -1.6 ± 0.5 |
| Candy ≥3 | 375 | 3,058 | 95.7 % | 97.3 % | -1.6 ± 0.4 |
| Hex of Draining ≥2 | 450 | 1,904 | 94.9 % | 96.5 % | -1.6 ± 0.5 |
| Chicken ≥3 | 450 | 2,047 | 95.8 % | 97.5 % | -1.7 ± 0.4 |
| Candy ≥2 | 600 | 2,747 | 96.0 % | 97.7 % | -1.7 ± 0.4 |
| Ore ≥2 | 450 | 6,732 | 95.5 % | 97.2 % | -1.7 ± 0.3 |
| Chicken ≥5 | 650 | 972 | 97.1 % | 98.9 % | -1.7 ± 0.5 |
| Egg | 375 | 4,589 | 94.8 % | 96.5 % | -1.7 ± 0.3 |
| Ore ≥3 | 450 | 4,388 | 95.2 % | 97.0 % | -1.8 ± 0.3 |
| Shiny Pebble ≥3 | 600 | 8,186 | 96.0 % | 97.9 % | -1.8 ± 0.2 |
| Cheese | 650 | 1,483 | 96.0 % | 97.9 % | -1.9 ± 0.5 |
| Hooligan ≥2 | 450 | 2,170 | 94.3 % | 96.2 % | -1.9 ± 0.5 |
| Pearl ≥2 | 450 | 17,659 | 95.3 % | 97.3 % | -2.0 ± 0.2 |
| Ore ≥5 | 450 | 1,933 | 94.8 % | 96.8 % | -2.0 ± 0.5 |
| 20 or more different symbols | 650 | 9,194 | 95.2 % | 97.3 % | -2.1 ± 0.2 |
| Mining Pick | 150 | 1,814 | 94.4 % | 96.4 % | -2.1 ± 0.5 |
| Shiny Pebble ≥5 | 600 | 1,933 | 96.3 % | 98.4 % | -2.1 ± 0.4 |
| Sapphire ≥2 | 600 | 7,318 | 95.6 % | 97.7 % | -2.2 ± 0.2 |
| Chick | 450 | 4,764 | 94.5 % | 96.7 % | -2.2 ± 0.3 |
| no reroll token | 375 | 9,401 | 93.7 % | 96.2 % | -2.5 ± 0.3 |
| Goldfish ≥2 | 375 | 897 | 93.8 % | 96.6 % | -2.9 ± 0.8 |
| Mouse | 600 | 3,053 | 93.2 % | 96.2 % | -3.0 ± 0.5 |
| Sapphire ≥3 | 450 | 1,834 | 95.2 % | 98.3 % | -3.1 ± 0.5 |
| Egg ≥2 | 450 | 992 | 93.5 % | 96.7 % | -3.2 ± 0.8 |
| more than 40 symbols | 650 | 1,099 | 95.2 % | 98.4 % | -3.3 ± 0.6 |
| Pearl ≥3 | 450 | 7,790 | 94.2 % | 97.6 % | -3.4 ± 0.3 |
| Chick ≥2 | 450 | 969 | 93.3 % | 96.9 % | -3.6 ± 0.8 |
| more than 30 symbols | 600 | 4,903 | 93.7 % | 97.5 % | -3.8 ± 0.3 |
| Sapphire ≥5 | 600 | 335 | 94.3 % | 98.5 % | -4.2 ± 1.3 |
| Miner ≥2 | 650 | 1,611 | 92.9 % | 97.4 % | -4.5 ± 0.6 |
| Urn ≥2 | 375 | 464 | 91.2 % | 95.9 % | -4.7 ± 1.3 |
| Hex of Hoarding | 600 | 5,024 | 91.1 % | 96.0 % | -4.9 ± 0.4 |
| Hex of Destruction | 600 | 10,568 | 91.1 % | 96.1 % | -5.1 ± 0.3 |
| Pearl ≥5 | 450 | 1,600 | 92.2 % | 97.9 % | -5.7 ± 0.7 |
| Hex of Hoarding ≥2 | 600 | 680 | 89.0 % | 95.8 % | -6.8 ± 1.2 |
| Dud ≥5 | 777 | 375 | 89.6 % | 97.5 % | -7.9 ± 1.6 |
| Hex of Destruction ≥2 | 600 | 1,273 | 86.7 % | 95.8 % | -9.1 ± 1.0 |

### Example: miners and many symbols

Games won in the end (%), by miners owned at the start of the stage. In brackets: games at the same stage with similar income and coins. Fewer than 200 games: empty.

| rent due | 0 miners, up to 30 symbols | 1 miner, up to 30 symbols | 2 miners, up to 30 symbols | 0 miners, more than 30 symbols | 1 miner, more than 30 symbols | 2 miners, more than 30 symbols |
|---|---|---|---|---|---|---|
| 150 | 96.4 (96.1) | 95.8 (96.3) | 95.0 (96.4) |  |  |  |
| 225 | 96.6 (96.2) | 95.7 (96.4) | 94.4 (96.5) |  |  |  |
| 300 | 96.9 (96.4) | 95.7 (96.4) | 93.2 (96.5) | 95.4 (97.0) | 94.0 (97.3) |  |
| 375 | 97.6 (97.1) | 96.2 (96.8) | 93.7 (96.8) | 95.2 (97.6) | 93.2 (97.5) | 89.6 (97.7) |
| 450 | 97.9 (97.4) | 96.3 (97.0) | 93.2 (96.8) | 96.0 (97.9) | 93.1 (97.3) | 90.3 (97.3) |
| 600 | 98.4 (97.9) | 96.9 (97.3) | 94.8 (96.9) | 96.1 (98.0) | 92.5 (97.1) | 87.1 (96.8) |
| 650 | 99.0 (98.7) | 98.1 (98.2) | 96.7 (97.8) | 97.3 (98.5) | 94.3 (97.6) | 88.9 (97.2) |
| 700 | 99.5 (99.3) | 98.9 (99.0) | 98.0 (98.6) | 98.2 (99.0) | 96.5 (98.4) | 92.8 (98.1) |
| 777 | 99.6 (99.5) | 99.2 (99.2) | 98.8 (99.1) | 98.7 (99.1) | 97.1 (98.5) | 95.0 (98.2) |

Pick rate of a further miner (%), in brackets the usual rate at the same point.

| stage | 0 miners, up to 30 symbols | 1 miner, up to 30 symbols | 2 miners, up to 30 symbols | 0 miners, more than 30 symbols | 1 miner, more than 30 symbols | 2 miners, more than 30 symbols |
|---|---|---|---|---|---|---|
| early (rents 25 to 100) | 53.0 (46.6) | 8.5 (33.5) | 6.5 (28.6) |  |  |  |
| middle (150 to 375) | 13.4 (10.7) | 4.7 (10.8) | 8.7 (10.7) | 12.8 (10.3) | 16.4 (10.3) | 10.0 (10.3) |
| late (450 to 777) | 13.3 (13.4) | 10.5 (12.7) | 16.5 (13.2) | 13.6 (14.7) | 25.3 (13.8) | 28.5 (14.1) |
| landlord fight | 24.8 (29.4) | 40.3 (29.3) | 44.9 (29.3) | 24.7 (29.2) | 46.1 (29.2) | 50.7 (29.2) |

### Taken only when two things come together

"Usual" is the rate at the same point of the game.

| offered | A | B | usual | only A | only B | both | N |
|---|---|---|---|---|---|---|---|
| Sloth | Flower | Checkered Flag | 6 % | 7 % | 68 % | 92 % | 562 |
| Omelette | Egg | Frying Pan Essence | 7 % | 30 % | 65 % | 93 % | 173 |
| King Midas | Triple Coins | Triple Coins Essence | 8 % | 41 % | 49 % | 93 % | 197 |
| Nori the Rabbit Essence | Rabbit ≥2 | Rabbit Fluff ≥2 | 17 % | 74 % | 67 % | 99 % | 197 |
| Monkey | Oswald the Monkey | Oswald the Monkey Essence | 12 % | 62 % | 65 % | 96 % | 108 |
| Candy | Jack-o'-lantern Essence | Toddler ≥3 | 12 % | 50 % | 68 % | 95 % | 169 |
| Billionaire | Bounty Hunter | Zaroff's Contract | 8 % | 14 % | 36 % | 88 % | 594 |
| King Midas | King Midas | more than 30 symbols | 8 % | 58 % | 15 % | 88 % | 180 |
| Compost Heap | Mrs. Fruit | Watering Can | 12 % | 35 % | 66 % | 92 % | 215 |
| Dog | Quigley the Wolf Essence | Wolf ≥2 | 13 % | 54 % | 50 % | 92 % | 212 |
| Piñata | Jack-o'-lantern Essence | Toddler ≥2 | 16 % | 52 % | 75 % | 93 % | 272 |
| Egg | Omelette | Frying Pan Essence | 18 % | 42 % | 75 % | 93 % | 550 |
| Three-Sided Die | Gambler ≥2 | estimated win chance below 80 % | 12 % | 58 % | 23 % | 90 % | 147 |
| Egg | Egg | Frying Pan | 15 % | 19 % | 68 % | 90 % | 468 |
| Mrs. Fruit | Watering Can | Peach ≥2 | 14 % | 28 % | 73 % | 89 % | 304 |
| Mrs. Fruit | Orange ≥2 | Peach ≥2 | 13 % | 68 % | 73 % | 88 % | 494 |
| Banana Peel | Ricky the Banana Essence | Banana Peel ≥2 | 4 % | 57 % | 23 % | 83 % | 118 |
| Wolf | Rusty Gear | Wolf ≥2 | 7 % | 10 % | 57 % | 85 % | 133 |
| Monkey | Coconut | Oswald the Monkey Essence | 19 % | 63 % | 67 % | 94 % | 329 |
| Wolf | Moon | Quigley the Wolf | 7 % | 37 % | 57 % | 84 % | 211 |

### Usually taken, but not when two things come together

"Usual" is the rate at the same point of the game.

| offered | A | B | usual | only A | only B | both | N |
|---|---|---|---|---|---|---|---|
| Essence Capsule | estimated win chance below 50 % | income too low | 85 % | 34 % | 42 % | 17 % | 436 |
| Essence Capsule | estimated win chance below 80 % | income too low | 83 % | 47 % | 42 % | 22 % | 773 |
| Silver Arrow | Comedian ≥3 | coins above 3 rents | 84 % | 64 % | 56 % | 25 % | 123 |
| Silver Arrow | Coin ≥3 | coins above 3 rents | 84 % | 83 % | 56 % | 29 % | 108 |
| Golden Arrow | Jellyfish | coins above 3 rents | 83 % | 83 % | 62 % | 32 % | 179 |
| Wildcard | Jellyfish | coins above 3 rents | 81 % | 74 % | 66 % | 33 % | 192 |
| Removal Capsule | fewer than 20 symbols | estimated win chance below 80 % | 84 % | 73 % | 71 % | 40 % | 197 |
| Golden Arrow | more than 30 symbols | coins above 3 rents | 82 % | 85 % | 62 % | 42 % | 245 |
| Wildcard | Coin ≥2 | coins above 3 rents | 79 % | 79 % | 66 % | 37 % | 114 |
| Removal Capsule | fewer than 20 symbols | income too low | 80 % | 73 % | 69 % | 41 % | 272 |
| Hustling Capsule | estimated win chance below 80 % | income too low | 70 % | 58 % | 53 % | 36 % | 804 |
| Dove | Coal ≥2 | Diamond ≥2 | 69 % | 60 % | 61 % | 31 % | 156 |
| Hex of Destruction | Coal | Hooligan | 71 % | 59 % | 59 % | 40 % | 473 |
| Hex of Destruction | Coal | Green Pepper | 72 % | 59 % | 61 % | 43 % | 445 |

## Skips and rerolls

| rent due | symbol offer skipped | rerolled, if a token is there | item offer skipped |
|---|---|---|---|
| 25 | 1 % | – | – |
| 50 | 10 % | 16 % | 0 % |
| 100 | 19 % | 12 % | 0 % |
| 150 | 23 % | 4 % | 1 % |
| 225 | 26 % | 5 % | 2 % |
| 300 | 29 % | 3 % | 2 % |
| 375 | 29 % | 13 % | 4 % |
| 450 | 31 % | 13 % | 5 % |
| 600 | 35 % | 13 % | 6 % |
| 650 | 35 % | 17 % | 8 % |
| 700 | 39 % | 27 % | 9 % |
| 777 | 31 % | 45 % | 9 % |
| landlord fight | 18 % | 19 % | 28 % |

## Removals

| rent due | symbols removed per game | spins with an unused token |
|---|---|---|
| 25 | 0.00 | 0 % |
| 50 | 0.00 | 1 % |
| 100 | 0.01 | 6 % |
| 150 | 0.64 | 52 % |
| 225 | 0.60 | 19 % |
| 300 | 1.15 | 33 % |
| 375 | 0.74 | 18 % |
| 450 | 1.56 | 19 % |
| 600 | 0.75 | 12 % |
| 650 | 1.57 | 16 % |
| 700 | 0.84 | 9 % |
| 777 | 1.39 | 30 % |
| landlord fight, payment 1 | 0.98 | 4 % |
| landlord fight, payment 2 | 0.79 | 19 % |

In brackets: share of the games that owned the symbol in which at least one copy was removed, in %.

| stage | removed most often | common, but removed least often |
|---|---|---|
| middle (150 to 375) | Flower (96), Bee (92), Cherry (52), Goose (47), Crow (46), Jellyfish (45), Mouse (45), Hex of Destruction (38), Crab (38), Chicken (37), Coin (33), Hex of Hoarding (33) | Buffing Capsule (0), Chemical Seven (0), Dud (0), Eldritch Creature (0), Essence Capsule (0), Frozen Fossil (0), Golden Arrow (0), Highlander (0), Hustling Capsule (0), Item Capsule (0), Wealthy Capsule (0), Matryoshka Doll 1 (0) |
| late (from 450) | Cat (53), Three-Sided Die (48), Cherry (47), Pearl (46), Coin (45), Dove (43), Golden Arrow (41), Jellyfish (38), Hooligan (38), Amethyst (38), Geologist (36), Pear (35) | Dud (0), Midas Bomb (0), Reroll Capsule (0), Item Capsule (0), Void Creature (0), Chemical Seven (0), Void Fruit (0), Essence Capsule (0), Buffing Capsule (0), Time Capsule (0), Void Stone (0), Hustling Capsule (0) |

## Appendix: what moves the first-time pick rate

For the first offer of every card: the owned cards with which it is taken more or less, the three strongest each. In brackets the pick rate in %, without → with that card, compared at the same point of the game. **Bold** is the card itself: none owned → the first offer after it was first added. Method and warnings as under "Pairs"; cards without a clear influence are left out.

| card | first time | taken more with | taken less with |
|---|---|---|---|
| 5th Ace | 6 % | Golden Carrot (18 → 29) | – |
| 5th Ace Essence | 6 % | – | Magpie (26 → 9), Bee (25 → 12), Snail (24 → 11) |
| Adoption Papers | 34 % | Diver (35 → 59), Lucky Carrot (38 → 60), Credit Card Essence (36 → 56) | Instant Ramen Essence (35 → 19), Magpie (35 → 21), Pearl (43 → 32) |
| Amethyst | 28 % | Cleaning Rag Essence (26 → 65), Dame (19 → 47), Light Bulb (31 → 47) | Golem (26 → 18), Chemical Seven (24 → 14), Recycling (23 → 15) |
| Anchor | 33 % | Diver (6 → 55), Pirate (9 → 56), Snail (28 → 48) | Pearl (21 → 9), General Zaroff (13 → 6), Golem (16 → 9) |
| Ancient Lizard Blade | 49 % | Target (62 → 70), Spirit (50 → 57), Zaroff's Contract (40 → 47) | Credit Card Essence (54 → 36), Quantum Symbol Bomb (41 → 31), Golden Arrow (41 → 34) |
| Ancient Lizard Blade Essence | 13 % | – | Instant Ramen Essence (11 → 4) |
| Anthropology Degree | 60 % | Jack-o'-lantern (54 → 63), Hooligan (65 → 74), Toddler (59 → 67) | Lucky Carrot (43 → 28), Credit Card Essence (64 → 53), Swapping Device (45 → 34) |
| Anthropology Degree Essence | 24 % | Barrel of Dwarves (21 → 50), Bartender (22 → 40), Diver (21 → 37) | Compost Heap (22 → 7), General Zaroff (23 → 11), Magpie (18 → 5) |
| Apple | 16 % | Fruit Basket Essence (13 → 48), Orange (15 → 22), Peach (15 → 22) | Recycling (12 → 5), Magpie (31 → 25), Lucky Capsule (16 → 10) |
| Banana | 11 % | Ricky the Banana (3 → 82), Ricky the Banana Essence (14 → 83), Banana Peel (10 → 64) | Lunchbox (12 → 5), X-ray Machine (14 → 9) |
| Banana Peel | 6 % | Ricky the Banana (2 → 54), Ricky the Banana Essence (8 → 64), Banana (6 → 30) | – |
| Bar of Soap | 42 % | Goldfish (43 → 74), Compost Heap Essence (35 → 66), Jack-o'-lantern (32 → 60) | Frozen Pizza Essence (31 → 20), General Zaroff (26 → 16), Lucky Carrot (27 → 17) |
| Barrel of Dwarves | 54 % | Dwarven Anvil (54 → 71), Anthropology Degree Essence (59 → 75), Cultist (63 → 77) | Instant Ramen Essence (56 → 40), Barrel of Dwarves Essence (61 → 53), Ritual Candle (60 → 54) |
| Barrel of Dwarves Essence | 18 % | Dwarf (13 → 26), Barrel of Dwarves (16 → 30), Snail (17 → 23) | Dwarven Anvil (20 → 7), Wine (20 → 11), General Zaroff (18 → 9) |
| Bartender | 24 % | Dwarven Anvil (18 → 37), Dwarf (18 → 36), Anthropology Degree Essence (21 → 41) | Recycling (21 → 13), Compost Heap (22 → 15), Barrel of Dwarves Essence (20 → 14) |
| Bear | 17 % | Beehive (7 → 79), Honey (6 → 65), Maxwell the Bear Essence (13 → 48) | – |
| Beastmaster | 50 % | Dove (43 → 66), Eldritch Creature (41 → 63), **itself** (41 → 60) | Golem (49 → 29), Mine (49 → 29), X-ray Machine (47 → 31) |
| Bee | 4 % | Hearts (53 → 73), **itself** (50 → 63), Diamonds (53 → 68) | – |
| Beehive | 19 % | Bear (17 → 46), Goldilocks (16 → 40), Maxwell the Bear (14 → 33) | Bee (25 → 14), Snail (21 → 9), Spades (20 → 9) |
| Beer | 25 % | Dwarf (9 → 62), Happy Hour (20 → 52), Dwarven Anvil (16 → 47) | Barrel of Dwarves Essence (23 → 5), General Zaroff (24 → 10), Wine (24 → 12) |
| Big Ore | 32 % | Geologist (20 → 75), X-ray Machine Essence (24 → 77), Kyle the Kernite Essence (25 → 62) | Compost Heap (28 → 15), General Zaroff (28 → 18), Pearl (34 → 26) |
| Big Symbol Bomb | 66 % | Credit Card Essence (68 → 84), Geologist (66 → 73) | Snail (47 → 31), Turtle (52 → 38), Hearts (42 → 28) |
| Big Symbol Bomb Essence | 76 % | Golden Arrow (79 → 85), Credit Card Essence (78 → 84) | Hex of Destruction (82 → 67), Magpie (84 → 67), Snail (84 → 68) |
| Big Urn | 45 % | Hooligan (28 → 73), Grave Robber (32 → 67), Spirit (33 → 56) | Tomb (33 → 22), General Zaroff (29 → 20), Oyster (29 → 20) |
| Billionaire | 10 % | General Zaroff (14 → 83), Robin Hood (14 → 77), **itself** (26 → 71) | Geologist (21 → 11), Comedian (22 → 12), Diver (21 → 12) |
| Birdhouse | 27 % | Chicken (20 → 64), Chick (26 → 70), Birdhouse Essence (26 → 70) | Golem (25 → 19), Mine (21 → 15), Instant Ramen Essence (20 → 15) |
| Birdhouse Essence | 15 % | Chick (15 → 60), Chicken (11 → 54), Egg (16 → 53) | Coal (18 → 12), Oyster (19 → 13), Snail (22 → 16) |
| Black Cat | 46 % | Cat (22 → 52), Pizza the Cat (37 → 62), Copycat (27 → 54) | Instant Ramen Essence (45 → 25), Golden Carrot (28 → 16), Lucky Carrot (30 → 20) |
| Black Pepper | 32 % | Chili Powder (33 → 53), Snail (31 → 42), Magpie (31 → 43) | Instant Ramen Essence (34 → 9), Copycat (34 → 25), Credit Card Essence (34 → 29) |
| Black Pepper Essence | 16 % | – | Instant Ramen Essence (17 → 1), Golden Carrot (15 → 7), Credit Card Essence (17 → 12) |
| Black Suits Essence | 10 % | Snail (37 → 46), Turtle (29 → 37), Bee (38 → 45) | – |
| Blue Pepper | 16 % | Chili Powder (17 → 39) | Instant Ramen Essence (15 → 7), Magpie (16 → 9), Spades (16 → 10) |
| Blue Pepper Essence | 23 % | – | Instant Ramen Essence (23 → 7), Hearts (14 → 7) |
| Booster Pack | 74 % | Credit Card Essence (80 → 90) | Snail (40 → 19), Bee (41 → 24), Mouse (58 → 44) |
| Booster Pack Essence | 71 % | – | Golden Carrot (55 → 46) |
| Bounty Hunter | 14 % | Zaroff's Contract (7 → 69), General Zaroff (7 → 63), Thief (13 → 59) | Geologist (13 → 5), Diver (13 → 5), Comedian (13 → 7) |
| Bowling Ball | 51 % | Spirit (51 → 60), Tomb (49 → 58), Golden Egg (42 → 47) | Credit Card Essence (56 → 44), Comfy Pillow (23 → 16), Lucky Carrot (37 → 28) |
| Bowling Ball Essence | 47 % | – | Golden Carrot (35 → 23), Hearts (14 → 5), Diamonds (14 → 3) |
| Bronze Arrow | 67 % | Quiver (59 → 87), Amethyst (61 → 78), Target (69 → 82) | Golden Arrow (61 → 47), King Midas (53 → 38), Comedian (63 → 51) |
| Brown Pepper | 42 % | Chili Powder (25 → 42) | Instant Ramen Essence (36 → 7), Credit Card Essence (33 → 25), Golden Carrot (23 → 14) |
| Brown Pepper Essence | 12 % | – | Instant Ramen Essence (12 → 3) |
| Bubble | 39 % | Goldfish (42 → 66), Toddler (38 → 53), Jack-o'-lantern (39 → 54) | Frozen Pizza Essence (38 → 8), General Zaroff (32 → 22), Recycling (26 → 14) |
| Buffing Capsule | 45 % | Telescope Essence (47 → 83), Protractor Essence (56 → 79), Capsule Machine (60 → 76) | Frozen Pizza Essence (58 → 31), Spades (23 → 10), Magpie (19 → 6) |
| Candy | 20 % | Jack-o'-lantern (15 → 57), Jack-o'-lantern Essence (21 → 66), Toddler (5 → 45) | Frozen Pizza Essence (17 → 3), General Zaroff (20 → 7) |
| Capsule Machine | 64 % | Lefty the Rabbit (55 → 60) | Snail (20 → 12), Mouse (45 → 38), Bee (19 → 14) |
| Capsule Machine Essence | 61 % | Capsule Machine (60 → 76), Magpie (40 → 55), Bee (41 → 53) | – |
| Card Shark | 15 % | General Zaroff (10 → 35), Anthropology Degree Essence (12 → 29), Bounty Hunter (16 → 24) | Oyster (18 → 11), Golem (13 → 7), Recycling (11 → 5) |
| Cardboard Box | 73 % | Golden Carrot (63 → 72), Frozen Pizza Essence (75 → 83) | Magpie (51 → 29), Bee (56 → 38), Hex of Destruction (75 → 58) |
| Cardboard Box Essence | 75 % | – | Magpie (67 → 36), Snail (68 → 46), Bee (69 → 48) |
| Cat | 12 % | Copycat (11 → 83), Lucky Cat (7 → 49), Pizza the Cat (8 → 42) | Ricky the Banana (11 → 6) |
| Checkered Flag | 17 % | Sloth (13 → 65), Robin Hood (8 → 39), Turtle (9 → 16) | Instant Ramen Essence (15 → 5) |
| Checkered Flag Essence | 30 % | Robin Hood (27 → 54), Billionaire (22 → 29) | Instant Ramen Essence (34 → 19) |
| Cheese | 13 % | Mouse (7 → 73), **itself** (18 → 35), Frying Pan Essence (4 → 18) | – |
| Chef | 43 % | Pear (33 → 72), Omelette (36 → 66), Watermelon (34 → 61) | Golem (40 → 22), Mine (42 → 23), Recycling (35 → 21) |
| Chemical Seven | 55 % | **itself** (56 → 79), Mobius Strip (49 → 69), Item Capsule (55 → 74) | Looting Glove Essence (55 → 31), Frozen Pizza Essence (57 → 36), Golden Carrot (54 → 37) |
| Cherry | 3 % | Mrs. Fruit (4 → 57), Fruit Basket Essence (6 → 42), Seed (10 → 24) | – |
| Chick | 7 % | Birdhouse Essence (4 → 56), Chicken Coop (3 → 40), Birdhouse (4 → 19) | – |
| Chicken | 9 % | Birdhouse Essence (13 → 29), Frying Pan Essence (7 → 18), Chicken Coop (9 → 21) | – |
| Chicken Coop | 25 % | Chicken (18 → 64), Golden Egg (14 → 47), Chick (23 → 55) | Lucky Carrot (13 → 3), Diamond (27 → 19), Comedian (17 → 10) |
| Chicken Coop Essence | 8 % | Chicken Coop (8 → 50), Egg (9 → 31), Chick (8 → 27) | Magpie (19 → 3), Snail (19 → 4), Bee (19 → 6) |
| Chili Powder | 55 % | Brown Pepper (49 → 61), Green Pepper (48 → 59), Yellow Pepper (49 → 59) | Credit Card Essence (59 → 42), Lucky Carrot (39 → 24), Comfy Pillow (30 → 20) |
| Cleaning Rag | 60 % | Diamond (45 → 64), Emerald (49 → 67), Sapphire (54 → 71) | Compost Heap (46 → 28), Golden Carrot (43 → 27), Lucky Carrot (46 → 31) |
| Cleaning Rag Essence | 65 % | Diamond (51 → 72), Coal (67 → 87), Golem (62 → 78) | Compost Heap (52 → 33), Chick (64 → 52), Frying Pan (61 → 50) |
| Clear Sky | 26 % | Moon (24 → 55), Rabbit (24 → 37), Wolf (24 → 38) | Hex of Destruction (26 → 17) |
| Clear Sky Essence | 8 % | Snail (25 → 40), Bee (24 → 38), Turtle (20 → 33) | – |
| Clubs | 2 % | **itself** (33 → 52), Hearts (29 → 40), Spades (29 → 40) | – |
| Coal | 65 % | Time Machine Essence (18 → 79), Cleaning Rag Essence (24 → 54), Diamond (15 → 30) | Birdhouse Essence (29 → 9), Compost Heap (25 → 13), Fruit Basket Essence (25 → 13) |
| Coconut | 30 % | Monkey (14 → 80), Mrs. Fruit (26 → 76), Oswald the Monkey (25 → 70) | X-ray Machine (30 → 23), Coal (32 → 27), Golem (31 → 24) |
| Coconut Half | 32 % | Fruit Basket Essence (23 → 69), Monkey (20 → 59), Oswald the Monkey (22 → 59) | Golem (28 → 20), Lucky Carrot (25 → 18), Magpie (18 → 9) |
| Coffee | 27 % | Hex of Hoarding (27 → 38), Spirit (27 → 35), General Zaroff (23 → 31) | Credit Card Essence (32 → 21), Geologist (28 → 18), Diamond (30 → 24) |
| Coffee Essence | 66 % | Popsicle Essence (71 → 78) | Clubs (12 → 2), Bee (17 → 8), Hearts (13 → 3) |
| Coin | 5 % | Coin on a String Essence (14 → 56), Pirate (14 → 55), Coin on a String (11 → 49) | Frozen Pizza Essence (12 → 4) |
| Coin on a String | 48 % | Coin (30 → 53), Ritual Candle (36 → 43) | Instant Ramen Essence (46 → 28), Credit Card Essence (42 → 31), Triple Coins Essence (42 → 31) |
| Coin on a String Essence | 38 % | Coin (22 → 51), King Midas (23 → 31), Hex of Midas (27 → 33) | Credit Card Essence (30 → 21), Golden Carrot (24 → 17) |
| Comedian | 56 % | **itself** (48 → 75), Ricky the Banana (49 → 76), Banana Peel (48 → 73) | Golden Carrot (51 → 31), Lucky Carrot (52 → 38), Golem (55 → 42) |
| Comfy Pillow | 44 % | Golden Carrot (68 → 86), Credit Card Essence (50 → 63), Lucky Carrot (66 → 79) | Instant Ramen Essence (45 → 31), Hex of Hoarding (35 → 24), Hex of Destruction (52 → 42) |
| Comfy Pillow Essence | 35 % | Golden Carrot (56 → 76), Lucky Carrot (50 → 65), Credit Card Essence (42 → 56) | Hex of Destruction (44 → 35), Hex of Hoarding (28 → 20), Zaroff's Contract (51 → 44) |
| Compost Heap | 21 % | Fruit Basket Essence (21 → 55), Watering Can (25 → 51), Mrs. Fruit (20 → 44) | Coal (22 → 16), Cleaning Rag Essence (20 → 14) |
| Compost Heap Essence | 41 % | Fruit Basket Essence (35 → 58), Watermelon (31 → 50), Hex of Destruction (46 → 55) | Coal (51 → 42), Credit Card Essence (31 → 24), Comedian (33 → 26) |
| Conveyor Belt | 21 % | Beehive (21 → 58), Frying Pan Essence (22 → 49), Honey (22 → 42) | Compost Heap (24 → 16) |
| Conveyor Belt Essence | 14 % | Golden Carrot (26 → 35), Big Symbol Bomb (24 → 33), Credit Card Essence (15 → 21) | Magpie (59 → 42), Snail (53 → 41), Hex of Destruction (27 → 18) |
| Copycat | 64 % | Cat (54 → 68), Black Cat (55 → 66), Pizza the Cat (61 → 67) | – |
| Copycat Essence | 6 % | – | Magpie (31 → 12), Snail (29 → 11), Turtle (22 → 9) |
| Cow | 19 % | Pizza the Cat Essence (16 → 34), Black Cat (15 → 26), **itself** (22 → 30) | – |
| Crab | 7 % | Diver (3 → 43), **itself** (22 → 43), Snail (22 → 37) | Pearl (14 → 4) |
| Crow | 6 % | Birdhouse Essence (6 → 56), Birdhouse (4 → 25), **itself** (28 → 39) | – |
| Cultist | 4 % | Eldritch Creature (11 → 63), General Zaroff (11 → 62), Frozen Fossil (10 → 32) | Geologist (14 → 9) |
| Cyan Pepper | 18 % | Chili Powder (12 → 29), Hex of Destruction (18 → 24), Hex of Hoarding (21 → 27) | Instant Ramen Essence (21 → 3), Lucky Carrot (12 → 4), Golem (18 → 12) |
| Cyan Pepper Essence | 25 % | Apple (23 → 29) | Instant Ramen Essence (25 → 8), Golden Carrot (21 → 11), Lucky Carrot (22 → 15) |
| Dame | 55 % | Amethyst (45 → 75), Coal (57 → 84), X-ray Machine (49 → 75) | Compost Heap (48 → 25), Chicken Coop (51 → 35), Golden Carrot (50 → 35) |
| Dark Humor | 49 % | Comedian (41 → 64), Credit Card Essence (48 → 58), Banana (46 → 55) | Instant Ramen Essence (50 → 33), Chicken (49 → 40), Chick (48 → 39) |
| Dark Humor Essence | 11 % | Comedian (8 → 40), Ricky the Banana (8 → 29), Banana Peel (9 → 27) | Lucky Carrot (14 → 7), General Zaroff (13 → 8), Golden Carrot (14 → 8) |
| Devil's Deal | 97 % | – | Snail (97 → 89), Cultist (97 → 90), Bee (97 → 91) |
| Devil's Deal Essence | 29 % | Hex of Destruction (26 → 44), Magpie (31 → 43), Hex of Hoarding (31 → 41) | Credit Card Essence (27 → 15), Lucky Carrot (27 → 15), Golden Carrot (27 → 15) |
| Diamond | 62 % | **itself** (45 → 69), Coal (67 → 85), Dame (50 → 66) | Golden Carrot (54 → 33), Removal Capsule (57 → 35), Compost Heap (52 → 32) |
| Diamonds | 1 % | **itself** (22 → 38), Spades (18 → 30), Clubs (16 → 25) | – |
| Dishwasher Essence | 64 % | – | Magpie (33 → 11), Snail (39 → 20), Bee (38 → 20) |
| Diver | 49 % | Pearl (29 → 56), Anchor (51 → 69), Goldfish (57 → 70) | **itself** (35 → 12), Geologist (41 → 25), Golden Carrot (37 → 23) |
| Dog | 52 % | Quigley the Wolf (25 → 63), Comedian (11 → 40), Quigley the Wolf Essence (15 → 46) | Ricky the Banana (30 → 21), Golem (31 → 21), Birdhouse (28 → 19) |
| Dove | 28 % | Telescope Essence (18 → 36), Matryoshka Doll 1 (49 → 65), Birdhouse Essence (31 → 46) | Cleaning Rag Essence (29 → 18), Recycling (15 → 7), Fruit Basket Essence (29 → 21) |
| Dwarf | 41 % | Dwarven Anvil (25 → 86), Beer (30 → 77), Bartender (33 → 75) | Comedian (38 → 28), Pirate (39 → 29), Quigley the Wolf (34 → 27) |
| Dwarven Anvil | 65 % | Dwarf (59 → 79), Barrel of Dwarves (53 → 70), Kyle the Kernite Essence (59 → 76) | Barrel of Dwarves Essence (55 → 23), Instant Ramen Essence (60 → 45), General Zaroff (54 → 47) |
| Dwarven Anvil Essence | 38 % | Dwarven Anvil (32 → 63), Dwarf (31 → 52), Bartender (38 → 54) | Barrel of Dwarves Essence (39 → 20), General Zaroff (39 → 34) |
| Egg | 26 % | Egg Carton (7 → 84), Frying Pan Essence (12 → 77), Chicken Coop (13 → 66) | – |
| Egg Carton | 30 % | Egg (28 → 69), Chick (27 → 60), Chicken (21 → 53) | Frying Pan Essence (21 → 5), Frying Pan (22 → 12), Instant Ramen Essence (22 → 11) |
| Egg Carton Essence | 17 % | Egg (16 → 48), Chicken (13 → 42), Chick (16 → 42) | Frying Pan Essence (16 → 2), Magpie (19 → 6), Hearts (18 → 6) |
| Eldritch Creature | 40 % | **itself** (26 → 61), Hex of Draining (43 → 68), Hex of Hoarding (48 → 73) | Golden Carrot (29 → 13), Lucky Capsule (40 → 23), Hustling Capsule (42 → 26) |
| Emerald | 15 % | Cleaning Rag Essence (11 → 54), **itself** (10 → 26), Cleaning Rag (9 → 19) | Recycling (9 → 3), Removal Capsule (14 → 7), Lucky Capsule (16 → 9) |
| Essence Capsule | 73 % | Capsule Machine (70 → 76), **itself** (79 → 85), Capsule Machine Essence (77 → 83) | Coal (79 → 73), Cleaning Rag Essence (81 → 75), Clubs (24 → 17) |
| Farmer | 32 % | Pear (26 → 66), Compost Heap (30 → 65), Chicken Coop (28 → 62) | Golem (31 → 18), Mine (31 → 18), Recycling (29 → 19) |
| Fertilizer | 13 % | Fruit Basket Essence (13 → 40), Chef (14 → 26), Farmer (16 → 26) | Turtle (24 → 18), Snail (28 → 21), Magpie (30 → 24) |
| Fertilizer Essence | 16 % | Fruit Basket Essence (16 → 36) | – |
| Fish Tank | 29 % | Goldfish (23 → 70) | Instant Ramen Essence (26 → 10), Lucky Carrot (18 → 6), Golden Carrot (16 → 4) |
| Fish Tank Essence | 20 % | Goldfish (15 → 50), Magpie (15 → 23) | Instant Ramen Essence (21 → 10) |
| Five-Sided Die | 45 % | Gambler (43 → 71), Lucky Dice (20 → 47), Hex of Destruction (41 → 50) | Three-Sided Die (48 → 38), General Zaroff (22 → 13), Recycling (16 → 8) |
| Flower | 1 % | Magpie (31 → 47), Clubs (26 → 36) | – |
| Flush | 12 % | Lucky Carrot (10 → 16) | Instant Ramen Essence (13 → 0) |
| Four-leaf Clover | 54 % | Spirit (57 → 66), Hooligan (60 → 67), Hex of Destruction (41 → 47) | Credit Card Essence (61 → 49), Wildcard (44 → 36), Rusty Gear (44 → 37) |
| Four-leaf Clover Essence | 46 % | – | Golden Carrot (37 → 22), Credit Card Essence (45 → 35), Magpie (11 → 1) |
| Frozen Fossil | 22 % | Eldritch Creature (14 → 52), **itself** (29 → 54), Hex of Hoarding (26 → 46) | Lucky Cat Essence (29 → 18), Coal (28 → 22), Cleaning Rag Essence (20 → 15) |
| Frozen Pizza | 71 % | – | Hex of Destruction (63 → 53), Turtle (42 → 31), Bee (32 → 21) |
| Frozen Pizza Essence | 62 % | Credit Card Essence (63 → 77), Diver (62 → 69), Geologist (61 → 68) | Magpie (47 → 13), Turtle (54 → 28), Snail (50 → 25) |
| Fruit Basket | 46 % | Compost Heap (30 → 59), Watermelon (33 → 60), Strawberry (35 → 59) | Instant Ramen Essence (44 → 24), Golden Carrot (29 → 18), Golem (45 → 34) |
| Fruit Basket Essence | 37 % | Compost Heap (28 → 62), Pear (24 → 50), Watermelon (25 → 51) | Bee (31 → 16), Magpie (27 → 11), Snail (28 → 14) |
| Frying Pan | 16 % | Egg (16 → 68), Frying Pan Essence (10 → 60), Chick (15 → 51) | Egg Carton (15 → 5), Egg Carton Essence (15 → 9) |
| Frying Pan Essence | 29 % | Omelette (22 → 66), Egg (25 → 63), Frying Pan (22 → 57) | Egg Carton (28 → 2), Egg Carton Essence (17 → 4), Comedian (19 → 10) |
| Gambler | 55 % | General Zaroff (22 → 67), Shrine (26 → 48), Anthropology Degree Essence (24 → 45) | Frozen Pizza Essence (28 → 8), Diver (26 → 12), Oyster (25 → 11) |
| General Zaroff | 39 % | Shrine (32 → 53), Hex of Hoarding (42 → 56), Barrel of Dwarves (34 → 47) | Oyster (25 → 7), Geologist (37 → 21), Golem (38 → 21) |
| Geologist | 54 % | Shiny Pebble (43 → 71), Sapphire (44 → 71), Pearl (36 → 62) | **itself** (41 → 16), Cleaning Rag Essence (60 → 44), Golden Carrot (44 → 32) |
| Golden Arrow | 86 % | – | Clubs (25 → 8), Spades (22 → 7), Hearts (23 → 8) |
| Golden Carrot Essence | 53 % | Magic Key (48 → 54) | Golden Carrot (41 → 26) |
| Golden Egg | 22 % | Frying Pan Essence (19 → 52), Chicken Coop (16 → 39), Hex of Destruction (24 → 36) | Recycling (14 → 5), Golden Carrot (17 → 8), Lucky Carrot (18 → 10) |
| Goldfish | 24 % | Fish Tank (10 → 81), Diver (11 → 55), Fish Tank Essence (16 → 58) | Pearl (23 → 14) |
| Goldilocks | 12 % | Beehive (12 → 39), Honey (11 → 35), Maxwell the Bear (14 → 21) | Snail (27 → 14), Spades (28 → 15), Hearts (28 → 15) |
| Golem | 26 % | Geologist (19 → 73), Kyle the Kernite Essence (24 → 73), **itself** (25 → 69) | General Zaroff (28 → 9), Compost Heap (26 → 16), Coal (29 → 20) |
| Goose | 4 % | Birdhouse Essence (6 → 52), **itself** (30 → 45), Birdhouse (3 → 17) | – |
| Grave Robber | 38 % | Big Urn (35 → 60), Urn (36 → 57), Tomb (36 → 54) | Hooligan (45 → 19), Instant Ramen Essence (38 → 18), Credit Card Essence (37 → 28) |
| Grave Robber Essence | 23 % | Tomb (22 → 38), Hooligan (20 → 33), Undertaker (20 → 34) | Clubs (17 → 4), Diamonds (17 → 4), Magpie (17 → 5) |
| Gray Pepper | 26 % | Chili Powder (25 → 45), Cardboard Box (24 → 38), Very Big Symbol Bomb Essence (29 → 42) | Instant Ramen Essence (30 → 5) |
| Gray Pepper Essence | 33 % | – | Golden Carrot (26 → 16) |
| Green Pepper | 70 % | Chili Powder (43 → 54) | Golden Carrot (39 → 22), Credit Card Essence (57 → 43), Instant Ramen Essence (59 → 47) |
| Green Pepper Essence | 35 % | Magpie (24 → 42), Hex of Destruction (29 → 40), Turtle (28 → 38) | Instant Ramen Essence (35 → 20), Credit Card Essence (36 → 27), Golden Carrot (34 → 22) |
| Guillotine | 6 % | Snail (24 → 33), Golden Carrot (16 → 25), Mining Pick Essence (18 → 27) | Chicken Coop (12 → 6) |
| Guillotine Essence | 3 % | – | Magpie (13 → 4), Bee (12 → 5), Hearts (13 → 5) |
| Happy Hour | 32 % | Wine (27 → 60), Beer (27 → 58), Bartender (29 → 53) | Barrel of Dwarves Essence (31 → 14), Instant Ramen Essence (35 → 20), Hex of Destruction (30 → 25) |
| Happy Hour Essence | 18 % | Bartender (17 → 40), Dwarven Anvil (16 → 28), Wine (16 → 27) | Barrel of Dwarves Essence (19 → 7), Hex of Destruction (18 → 9), Turtle (15 → 6) |
| Hearts | 2 % | **itself** (41 → 61), Spades (36 → 51), Diamonds (37 → 50) | – |
| Hex of Destruction | 31 % | Frozen Fossil (18 → 48), Ritual Candle Essence (11 → 41), Hex of Emptiness (12 → 39) | Coal (41 → 25), Diamond (17 → 8), Oyster (11 → 2) |
| Hex of Draining | 26 % | Eldritch Creature (5 → 53), Ritual Candle Essence (11 → 54), Hex of Emptiness (10 → 51) | Golem (18 → 11) |
| Hex of Emptiness | 2 % | Eldritch Creature (1 → 34), Holy Water (3 → 35), Ritual Candle Essence (3 → 36) | – |
| Hex of Hoarding | 18 % | Eldritch Creature (3 → 52), Ritual Candle Essence (8 → 51), Hex of Emptiness (8 → 47) | Dud (20 → 9), Golem (12 → 5) |
| Hex of Midas | 8 % | Triple Coins Essence (10 → 51), Holy Water (12 → 40), Coin on a String Essence (10 → 35) | Coin (18 → 10) |
| Hex of Tedium | 7 % | Ritual Candle Essence (6 → 49), Eldritch Creature (3 → 43), Hex of Emptiness (6 → 47) | Magpie (19 → 10) |
| Hex of Thievery | 5 % | Eldritch Creature (6 → 55), Hex of Emptiness (10 → 54), Frozen Fossil (8 → 51) | – |
| Highlander | 43 % | General Zaroff (31 → 44), Hex of Hoarding (50 → 62), Hex of Destruction (44 → 53) | Reroll Capsule (33 → 12), Item Capsule (39 → 19), Golden Carrot (32 → 15) |
| Holy Water | 26 % | Hex of Draining (25 → 51), Hex of Hoarding (31 → 57), Hex of Tedium (24 → 41) | Credit Card Essence (21 → 14) |
| Holy Water Essence | 8 % | Seed (17 → 24), Hex of Destruction (9 → 15), Snail (24 → 32) | – |
| Honey | 17 % | Bear (11 → 54), Beehive (11 → 41), Goldilocks (13 → 40) | Recycling (12 → 5), Bee (19 → 13), Snail (16 → 11) |
| Hooligan | 52 % | Big Urn (37 → 82), General Zaroff (27 → 66), Tomb (31 → 70) | Grave Robber (42 → 15), **itself** (36 → 13), Oyster (29 → 15) |
| Horseshoe | 52 % | Hex of Destruction (45 → 52), Tomb (49 → 56), Witch (46 → 52) | Instant Ramen Essence (53 → 29), Golden Carrot (38 → 21), Credit Card Essence (51 → 37) |
| Horseshoe Essence | 44 % | Hex of Destruction (38 → 47), Magpie (22 → 33), Ritual Candle (41 → 48) | Golden Carrot (38 → 26), Recycling (37 → 25), Lucky Carrot (38 → 29) |
| Hustling Capsule | 62 % | **itself** (53 → 70), Capsule Machine (45 → 59), Lucky Capsule (58 → 70) | Golden Carrot (45 → 25), Lucky Carrot (53 → 39), Frozen Pizza Essence (58 → 45) |
| Instant Ramen | 59 % | – | Hex of Destruction (53 → 44), Clubs (14 → 3), Comfy Pillow (29 → 19) |
| Instant Ramen Essence | 69 % | – | Hearts (35 → 24), Spades (35 → 25), Snail (40 → 33) |
| Item Capsule | 59 % | **itself** (52 → 70), Chili Powder (48 → 62), Reroll Capsule (55 → 71) | Capsule Machine Essence (55 → 35), Golden Carrot (49 → 30), Lucky Carrot (54 → 41) |
| Jack-o'-lantern | 40 % | Toddler (24 → 74), Candy (40 → 62), Piñata (42 → 64) | General Zaroff (26 → 14), Egg (47 → 40), Shiny Pebble (39 → 33) |
| Jack-o'-lantern Essence | 28 % | Toddler (13 → 50), Jack-o'-lantern (24 → 56), Piñata (33 → 58) | General Zaroff (30 → 17), Shiny Pebble (30 → 24), Bounty Hunter (30 → 24) |
| Jellyfish | 34 % | Diver (13 → 82), Snail (36 → 59), Oyster (28 → 48) | Pearl (35 → 18), Frozen Pizza Essence (24 → 14), General Zaroff (26 → 18) |
| Joker | 19 % | Anthropology Degree Essence (15 → 36), General Zaroff (15 → 33), Comedian (14 → 23) | Recycling (15 → 6), Golem (18 → 11), Essence Capsule (16 → 7) |
| Key | 36 % | Safe (22 → 72), Lockbox (23 → 72), Treasure Chest (19 → 63) | Lockpick (25 → 4), Pirate (19 → 3), Magic Key (21 → 5) |
| King Midas | 13 % | Triple Coins Essence (12 → 48), Triple Coins (12 → 38), **itself** (21 → 44) | Turtle (28 → 18), Snail (32 → 23), Mouse (23 → 15) |
| Kyle the Kernite | 44 % | Dwarven Anvil (29 → 65), Shiny Pebble (32 → 66), Mine (32 → 64) | Instant Ramen Essence (38 → 23), Lucky Carrot (31 → 20), Golden Carrot (29 → 17) |
| Kyle the Kernite Essence | 41 % | Golem (38 → 76), Shiny Pebble (31 → 64), Dwarven Anvil (30 → 60) | Golden Carrot (25 → 11), Lucky Carrot (29 → 17), Compost Heap (29 → 17) |
| Lefty the Rabbit | 22 % | Nori the Rabbit Essence (17 → 44), Nori the Rabbit (16 → 39), Lefty the Rabbit Essence (16 → 37) | Coal (29 → 21), Clubs (23 → 17), Golden Carrot (17 → 12) |
| Lefty the Rabbit Essence | 33 % | Rabbit (23 → 59), Lefty the Rabbit (28 → 61), Rabbit Fluff (24 → 50) | Coal (39 → 30), Banana (32 → 23), Banana Peel (30 → 23) |
| Lemon | 41 % | Hex of Destruction (34 → 41) | Instant Ramen Essence (42 → 11), Credit Card Essence (41 → 35), Golden Carrot (34 → 26) |
| Lemon Essence | 62 % | Magpie (21 → 41), Hex of Destruction (51 → 63), Goose (39 → 49) | Golden Carrot (52 → 35), Credit Card Essence (59 → 47), Swapping Device (50 → 38) |
| Light Bulb | 51 % | Amethyst (35 → 82), Diamond (23 → 56), X-ray Machine (38 → 65) | Compost Heap (40 → 19), Frozen Pizza Essence (39 → 21), Comedian (42 → 29) |
| Lime Pepper | 19 % | Recycling (19 → 40), Recycling Essence (22 → 43), Chili Powder (20 → 38) | Instant Ramen Essence (22 → 5), Snail (18 → 7), Magpie (16 → 6) |
| Lime Pepper Essence | 31 % | – | Credit Card Essence (32 → 24), Instant Ramen Essence (32 → 21), Quiver (28 → 21) |
| Lint Roller | 15 % | Rabbit Fluff (6 → 30), Lefty the Rabbit (15 → 32), Shedding Season (15 → 30) | Lint Roller Essence (17 → 9) |
| Lint Roller Essence | 26 % | Rabbit Fluff (20 → 38), Magpie (31 → 45), Bee (29 → 39) | – |
| Lockbox | 30 % | Pirate (19 → 65), Lockpick (20 → 64), Key (19 → 62) | Safe (25 → 9), Mega Chest (22 → 6), Treasure Chest (22 → 10) |
| Lockpick | 31 % | Lockbox (28 → 50), Mega Chest (30 → 53), Safe (31 → 49) | Instant Ramen Essence (33 → 13), Lockpick Essence (30 → 12), Magic Key (32 → 15) |
| Lockpick Essence | 38 % | Magpie (27 → 51), Snail (28 → 46), Turtle (30 → 45) | Magic Key (40 → 18), Lockpick (39 → 28), Pirate (40 → 29) |
| Looting Glove | 47 % | Treasure Map (53 → 68), Treasure Map Essence (51 → 65), Mega Chest (47 → 60) | Instant Ramen Essence (50 → 22), Chili Powder (41 → 34), Ricky the Banana Essence (43 → 35) |
| Looting Glove Essence | 43 % | Mega Chest (45 → 65), Treasure Map (46 → 65), Billionaire (34 → 49) | – |
| Lucky Capsule | 70 % | Dove (53 → 69), **itself** (55 → 66), Capsule Machine (50 → 57) | Golden Carrot (50 → 22), Lucky Carrot (57 → 35), Capsule Machine Essence (58 → 37) |
| Lucky Carrot Essence | 51 % | Magpie (36 → 60), Snail (37 → 59), Bee (37 → 54) | Golem (50 → 43) |
| Lucky Cat | 48 % | Cat (16 → 44), Pizza the Cat (36 → 56), Black Cat (31 → 46) | Hex of Destruction (49 → 40), Ricky the Banana (40 → 32), Egg (55 → 48) |
| Lucky Cat Essence | 11 % | Magpie (35 → 57), Snail (31 → 48), Turtle (24 → 38) | – |
| Lucky Dice | 24 % | Five-Sided Die (15 → 44), Three-Sided Die (19 → 35), General Zaroff (18 → 26) | Gambler (34 → 18), Credit Card Essence (26 → 18) |
| Lucky Dice Essence | 19 % | Five-Sided Die (13 → 32), Three-Sided Die (16 → 26), Reroll (18 → 24) | Gambler (22 → 12), Credit Card Essence (20 → 13) |
| Lucky Seven | 11 % | – | Spades (15 → 6), Snail (16 → 8), Instant Ramen Essence (14 → 9) |
| Lunchbox | 51 % | Frying Pan Essence (48 → 70), Fruit Basket Essence (46 → 66), Ricky the Banana (46 → 57) | Instant Ramen Essence (49 → 31), Snail (30 → 14), Spades (25 → 10) |
| Lunchbox Essence | 18 % | Compost Heap (15 → 23) | Instant Ramen Essence (19 → 8) |
| Magic Key | 40 % | Mega Chest (32 → 81), Treasure Chest (36 → 71), Treasure Map (39 → 68) | Lockpick Essence (33 → 13), Lockpick (38 → 20), Recycling (32 → 21) |
| Magpie | 1 % | **itself** (36 → 58), Snail (24 → 31) | – |
| Martini | 16 % | Dame (7 → 35), Happy Hour (12 → 20) | Magpie (16 → 9), Recycling (11 → 4), Hearts (16 → 11) |
| Matryoshka Doll 1 | 28 % | **itself** (36 → 53), Flower (26 → 39), Hex of Destruction (21 → 35) | Coal (35 → 27), Dud (15 → 8) |
| Maxwell the Bear | 11 % | Bear (7 → 49), Beehive (10 → 47), Goldilocks (12 → 46) | Spades (13 → 8) |
| Maxwell the Bear Essence | 16 % | Beehive (18 → 50), Honey (16 → 42), Bear (15 → 34) | Magpie (37 → 20), Snail (34 → 19), Hex of Destruction (22 → 12) |
| Mega Chest | 64 % | Magic Key (60 → 79), Lockpick (57 → 72), Lockpick Essence (58 → 74) | Hustling Capsule (62 → 40), Lucky Capsule (59 → 39), Buffing Capsule (56 → 36) |
| Midas Bomb | 40 % | Compost Heap Essence (38 → 68), Mine (39 → 65), Mega Chest (40 → 61) | Coal (40 → 23), Oyster (27 → 12), Diamond (46 → 34) |
| Milk | 52 % | Cat (3 → 40), Pizza the Cat Essence (28 → 62), Black Cat (29 → 56) | Frozen Pizza Essence (34 → 6), Hex of Destruction (49 → 40), Recycling (22 → 11) |
| Mine | 34 % | Golem (32 → 81), **itself** (33 → 79), Geologist (25 → 66) | General Zaroff (34 → 18), Coal (38 → 27), Compost Heap (32 → 22) |
| Miner | 40 % | X-ray Machine Essence (16 → 64), General Zaroff (16 → 56), X-ray Machine (17 → 56) | Dwarven Anvil (24 → 12), Geologist (19 → 7), Coal (37 → 28) |
| Mining Pick | 16 % | Golem (17 → 52), Mine (19 → 47), Miner (12 → 27) | Instant Ramen Essence (19 → 8), General Zaroff (21 → 13) |
| Mining Pick Essence | 17 % | Golem (18 → 33), Magpie (36 → 49), Ore (17 → 24) | – |
| Mobius Strip | 55 % | Looting Glove (45 → 50) | – |
| Mobius Strip Essence | 27 % | Lucky Carrot (25 → 36), Golden Carrot (24 → 32), Treasure Map (29 → 37) | Bee (16 → 6), Snail (16 → 6), Hex of Destruction (26 → 18) |
| Monkey | 29 % | Coconut (14 → 75), Oswald the Monkey (15 → 74), Compost Heap (18 → 72) | Golem (20 → 13), Fruit Basket Essence (17 → 11) |
| Moon | 35 % | Wolf (29 → 64), Quigley the Wolf (30 → 62), **itself** (31 → 63) | Golem (34 → 21), Compost Heap (34 → 24), Recycling (31 → 21) |
| Mouse | 11 % | Cheese (6 → 71), **itself** (27 → 39) | – |
| Mrs. Fruit | 31 % | Compost Heap (20 → 65), Cherry (25 → 49), Peach (26 → 49) | Fruit Basket Essence (31 → 20), **itself** (21 → 13), Recycling (20 → 11) |
| Ninja | 15 % | General Zaroff (7 → 57), Anthropology Degree Essence (10 → 34), Billionaire (14 → 34) | Geologist (12 → 4), Diver (12 → 4), Golem (13 → 5) |
| Ninja and Mouse | 2 % | Golden Carrot (4 → 10) | – |
| Nori the Rabbit | 29 % | Lefty the Rabbit (26 → 68), Rabbit (21 → 62), Rabbit Fluff (20 → 58) | Instant Ramen Essence (31 → 21), Compost Heap (24 → 16), Snail (19 → 11) |
| Nori the Rabbit Essence | 20 % | Lefty the Rabbit (17 → 68), Rabbit (13 → 39), Nori the Rabbit (17 → 40) | Snail (22 → 9), Magpie (21 → 8), Coal (24 → 13) |
| Oil Can | 57 % | – | Credit Card Essence (64 → 52) |
| Oil Can Essence | 66 % | – | Magpie (10 → 1), Bee (16 → 8), Hearts (10 → 1) |
| Omelette | 12 % | Frying Pan Essence (8 → 63), **itself** (6 → 39), Frying Pan (8 → 30) | Lucky Capsule (16 → 9) |
| Orange | 17 % | Fruit Basket Essence (9 → 67), Mrs. Fruit (7 → 50), Pirate (8 → 45) | Golem (14 → 8) |
| Ore | 32 % | Geologist (17 → 77), Miner (18 → 59), Kyle the Kernite Essence (22 → 63) | General Zaroff (25 → 9), Big Ore (25 → 16), Pearl (31 → 23) |
| Oswald the Monkey | 39 % | Monkey (30 → 69), Coconut (37 → 64), Ricky the Banana (35 → 60) | Instant Ramen Essence (40 → 28), Cultist (36 → 27), Pearl (42 → 36) |
| Oswald the Monkey Essence | 39 % | Monkey (30 → 65), Oswald the Monkey (34 → 67), Ricky the Banana (36 → 58) | Bee (33 → 19), Snail (33 → 19), Hex of Thievery (34 → 20) |
| Owl | 7 % | Birdhouse Essence (4 → 65), Birdhouse (3 → 27), **itself** (18 → 29) | – |
| Oyster | 4 % | Diver (5 → 69), Snail (26 → 58), **itself** (25 → 54) | Pearl (29 → 6), General Zaroff (13 → 5) |
| Peach | 14 % | Fruit Basket Essence (6 → 62), Mrs. Fruit (5 → 46), Fruit Basket (7 → 24) | Golem (11 → 5) |
| Pear | 18 % | Fruit Basket Essence (18 → 54), Farmer (15 → 49), Chef (13 → 46) | Hex of Destruction (23 → 16), Recycling (17 → 9), Miner (21 → 15) |
| Pearl | 5 % | Geologist (9 → 53), Diver (9 → 50), Cleaning Rag Essence (10 → 51) | General Zaroff (14 → 5), Zaroff's Contract (12 → 7) |
| Piggy Bank | 62 % | Hex of Destruction (56 → 65), White Pepper Essence (65 → 75), Seed (51 → 57) | Golden Carrot (53 → 37), Credit Card Essence (62 → 50), Instant Ramen Essence (64 → 51) |
| Piggy Bank Essence | 28 % | – | Golden Carrot (21 → 10), Lucky Carrot (22 → 13), Coal (37 → 29) |
| Pink Pepper | 26 % | Chili Powder (28 → 39), Coal (23 → 29), Omelette (28 → 34) | Instant Ramen Essence (30 → 3), Golden Carrot (27 → 12), Lucky Carrot (28 → 15) |
| Pink Pepper Essence | 25 % | Magpie (19 → 30), Goose (21 → 29), Crab (22 → 29) | Instant Ramen Essence (26 → 6), Golden Carrot (25 → 15), Credit Card Essence (27 → 20) |
| Pirate | 42 % | Mega Chest (33 → 63), General Zaroff (26 → 51), Treasure Chest (36 → 55) | **itself** (33 → 18), Diver (35 → 22), Removal Capsule (36 → 22) |
| Pizza the Cat | 38 % | Cat (8 → 38), Black Cat (21 → 49), Lucky Cat (25 → 45) | Instant Ramen Essence (27 → 12), Golem (33 → 26), Lucky Carrot (22 → 15) |
| Pizza the Cat Essence | 21 % | Cow (16 → 55), Cat (6 → 29), Black Cat (15 → 38) | Snail (13 → 5), Magpie (11 → 3), Bee (14 → 7) |
| Piñata | 27 % | Toddler (4 → 64), Jack-o'-lantern (18 → 66), Jack-o'-lantern Essence (21 → 66) | General Zaroff (23 → 6), Shiny Pebble (28 → 22), Billionaire (24 → 15) |
| Pool Ball | 43 % | – | Instant Ramen Essence (35 → 3), Credit Card Essence (32 → 22) |
| Pool Ball Essence | 30 % | – | Instant Ramen Essence (31 → 16), Golden Carrot (24 → 11), Lucky Carrot (25 → 16) |
| Popsicle Essence | 53 % | Swapping Device Essence (64 → 85), Cleaning Rag Essence (54 → 73), Bowling Ball Essence (62 → 79) | – |
| Present | 29 % | Toddler (12 → 65), Jack-o'-lantern (25 → 51), Jack-o'-lantern Essence (24 → 48) | General Zaroff (24 → 9), Frozen Pizza Essence (24 → 10), Shiny Pebble (32 → 26) |
| Protractor | 69 % | Seed (38 → 50), Hex of Destruction (51 → 58), Mouse (47 → 52) | – |
| Protractor Essence | 37 % | Dove (44 → 64), Comedian (41 → 52), Beastmaster (42 → 48) | Diamonds (11 → 1), Hearts (12 → 4), Spades (11 → 4) |
| Pufferfish | 16 % | Diver (4 → 66), Snail (15 → 36), Oyster (12 → 31) | Pearl (22 → 7), General Zaroff (13 → 6) |
| Purple Pepper | 53 % | Chili Powder (33 → 46), Lefty the Rabbit (38 → 46), Chicken Coop (37 → 47) | Instant Ramen Essence (45 → 27), Credit Card Essence (43 → 33), Pear (36 → 26) |
| Purple Pepper Essence | 43 % | – | Credit Card Essence (44 → 34), Oyster (25 → 18), Wildcard (38 → 32) |
| Quantum Symbol Bomb | 59 % | Credit Card Essence (62 → 78), Diver (61 → 74), Geologist (62 → 72) | Instant Ramen Essence (61 → 44), Hex of Destruction (61 → 47), Snail (54 → 40) |
| Quantum Symbol Bomb Essence | 59 % | Credit Card Essence (59 → 77), Very Big Symbol Bomb Essence (58 → 69), Geologist (60 → 65) | Magpie (72 → 55), Bee (70 → 59), Coal (59 → 50) |
| Quigley the Wolf | 30 % | Wolf (25 → 57), Dog (17 → 48), Moon (21 → 43) | Comedian (22 → 12), Golem (27 → 18), Instant Ramen Essence (23 → 14) |
| Quigley the Wolf Essence | 28 % | Wolf (23 → 52), Quigley the Wolf (24 → 51), Moon (24 → 41) | Magpie (32 → 10), Snail (32 → 12), Hex of Destruction (35 → 19) |
| Quiver | 64 % | Bronze Arrow (62 → 69) | – |
| Quiver Essence | 37 % | Bee (19 → 32), Bronze Arrow (33 → 44), Golden Arrow (40 → 51) | – |
| Rabbit | 35 % | Golden Carrot (9 → 72), Lucky Carrot (13 → 65), Nori the Rabbit Essence (14 → 50) | Cleaning Rag Essence (18 → 9), Coal (41 → 34), Compost Heap (16 → 8) |
| Rabbit Fluff | 44 % | Lint Roller (13 → 62), Lint Roller Essence (13 → 61), Nori the Rabbit Essence (18 → 54) | Dud (31 → 15), Cleaning Rag Essence (25 → 14), Ricky the Banana (34 → 26) |
| Rain | 8 % | Diamonds (30 → 48), Spades (31 → 46), Clubs (28 → 42) | – |
| Recycling | 72 % | – | Snail (28 → 17), Oyster (38 → 27), Hex of Destruction (60 → 52) |
| Recycling Essence | 71 % | Credit Card Essence (69 → 82) | Spades (41 → 18), Clubs (42 → 19), Hearts (42 → 22) |
| Red Pepper | 2 % | Chili Powder (3 → 31) | – |
| Red Pepper Essence | 6 % | Magpie (16 → 35), Snail (14 → 31), Turtle (11 → 24) | – |
| Red Suits Essence | 7 % | – | Snail (30 → 20), Magpie (33 → 22), Hex of Thievery (23 → 14) |
| Removal Capsule | 76 % | **itself** (78 → 87), Dud (68 → 81), Golem (83 → 88) | Hex of Destruction (83 → 74), Very Big Symbol Bomb Essence (84 → 74), Cardboard Box (84 → 78) |
| Reroll | 15 % | Five-Sided Die (11 → 28), Three-Sided Die (12 → 21) | Gambler (15 → 8), Instant Ramen Essence (15 → 8) |
| Reroll Capsule | 59 % | Credit Card Essence (68 → 84), Capsule Machine (61 → 74), **itself** (61 → 72) | Recycling (60 → 48), Capsule Machine Essence (62 → 51), Frozen Pizza Essence (66 → 55) |
| Reroll Essence | 15 % | Five-Sided Die (10 → 27) | Gambler (19 → 8), Snail (17 → 11) |
| Ricky the Banana | 41 % | Comedian (16 → 51), Banana (35 → 64), Oswald the Monkey (22 → 46) | Instant Ramen Essence (26 → 10), Lefty the Rabbit (23 → 12), Lucky Carrot (20 → 9) |
| Ricky the Banana Essence | 15 % | Ricky the Banana (6 → 59), Banana (11 → 60), Banana Peel (10 → 53) | Snail (13 → 7) |
| Ritual Candle | 18 % | Hex of Hoarding (19 → 54), Holy Water (13 → 45), Hex of Draining (16 → 43) | Instant Ramen Essence (17 → 6), Credit Card Essence (15 → 8), Dud (23 → 13) |
| Ritual Candle Essence | 9 % | Holy Water (9 → 49), Hex of Hoarding (7 → 33), Witch (8 → 27) | Magpie (18 → 5), Clubs (17 → 4), Snail (17 → 6) |
| Robin Hood | 37 % | Checkered Flag Essence (28 → 74), Target (38 → 63), Anthropology Degree Essence (32 → 54) | Recycling (30 → 17), Comedian (32 → 24), Golem (35 → 27) |
| Ruby | 16 % | Cleaning Rag Essence (11 → 58), **itself** (12 → 26), Cleaning Rag (12 → 19) | Recycling (11 → 4), Lucky Capsule (16 → 7) |
| Rusty Gear | 71 % | Triple Coins (71 → 77), Triple Coins Essence (72 → 78) | Telescope (61 → 53), Quiver (64 → 58), Credit Card Essence (78 → 72) |
| Rusty Gear Essence | 52 % | – | Golden Carrot (49 → 38), Clubs (11 → 2), Bee (12 → 4) |
| Safe | 27 % | Pirate (22 → 74), Lockpick (20 → 71), Magic Key (22 → 72) | Mega Chest (25 → 8), Lockbox (30 → 20), Treasure Chest (25 → 18) |
| Sand Dollar | 15 % | Diver (4 → 61), Snail (21 → 38), Oyster (16 → 26) | Pearl (21 → 8), General Zaroff (13 → 7), Recycling (14 → 8) |
| Sapphire | 16 % | Cleaning Rag Essence (7 → 63), Geologist (6 → 36), Oyster (12 → 30) | Pearl (15 → 8) |
| Seed | 5 % | Fertilizer Essence (11 → 69), Fertilizer (12 → 55), Watering Can Essence (9 → 40) | – |
| Shattered Mirror | 5 % | Snail (18 → 28), Magpie (21 → 31), Turtle (14 → 23) | – |
| Shattered Mirror Essence | 12 % | Magpie (26 → 49), Snail (23 → 42), Hex of Destruction (11 → 28) | Credit Card Essence (10 → 3), Comfy Pillow Essence (19 → 11), Recycling (14 → 8) |
| Shedding Season | 9 % | Nori the Rabbit Essence (10 → 29), Rabbit (7 → 22), Big Symbol Bomb (12 → 18) | Lint Roller Essence (15 → 7) |
| Shedding Season Essence | 18 % | Rabbit (15 → 25), Big Symbol Bomb (23 → 29) | Magpie (47 → 34), Turtle (37 → 27), Coal (20 → 12) |
| Shiny Pebble | 22 % | Cleaning Rag Essence (11 → 66), Geologist (7 → 57), Kyle the Kernite Essence (12 → 56) | Pearl (21 → 11), Coal (21 → 14), Ricky the Banana (15 → 9) |
| Shrine | 42 % | General Zaroff (32 → 69), Hex of Destruction (35 → 57), Zaroff's Contract (34 → 56) | Instant Ramen Essence (42 → 26), Credit Card Essence (41 → 28), Golden Carrot (33 → 19) |
| Shrine Essence | 7 % | – | Magpie (34 → 16), Snail (30 → 14), Goose (23 → 11) |
| Silver Arrow | 82 % | Void Portal Essence (87 → 93), White Pepper Essence (88 → 93) | Telescope (72 → 61), Golden Carrot (75 → 66), Matryoshka Doll 1 (62 → 49) |
| Sloth | 12 % | Checkered Flag (4 → 43), **itself** (10 → 20), Turtle (14 → 24) | – |
| Small Symbol Bomb | 38 % | Credit Card Essence (43 → 69), Diver (43 → 51), Geologist (44 → 50) | Instant Ramen Essence (43 → 14), Snail (33 → 21), Hearts (30 → 19) |
| Small Symbol Bomb Essence | 58 % | Credit Card Essence (61 → 71), Golden Arrow (63 → 70) | Magpie (72 → 45), Snail (71 → 46), Hex of Destruction (65 → 43) |
| Snail | 2 % | Diver (4 → 43), **itself** (47 → 66), Oyster (18 → 34) | Pearl (16 → 6) |
| Spades | 2 % | **itself** (47 → 65), Hearts (39 → 56), Clubs (35 → 52) | – |
| Spirit | 23 % | Dark Humor (17 → 27), Witch (19 → 29), Undertaker (18 → 26) | Recycling (17 → 6), Frozen Pizza Essence (21 → 10), Golden Carrot (26 → 16) |
| Strawberry | 15 % | Fruit Basket Essence (12 → 49), **itself** (11 → 34), Peach (13 → 24) | Oyster (16 → 10), Bee (23 → 16), Recycling (10 → 4) |
| Sun | 10 % | – | Magpie (25 → 17) |
| Sunglasses | 19 % | Comfy Pillow (40 → 47), Quantum Symbol Bomb (26 → 33) | – |
| Sunglasses Essence | 4 % | – | Magpie (20 → 6), Bee (19 → 9), Spades (19 → 9) |
| Swapping Device | 69 % | – | Credit Card Essence (79 → 66) |
| Swapping Device Essence | 73 % | – | Golden Carrot (57 → 49), Bee (13 → 7), Snail (17 → 11) |
| Swear Jar | 19 % | – | Magpie (15 → 7), Diamonds (14 → 6), Oyster (11 → 5) |
| Swear Jar Essence | 20 % | – | Hex of Destruction (31 → 24), Snail (50 → 41), Goose (43 → 36) |
| Target | 33 % | Robin Hood (19 → 58), Bronze Arrow (17 → 41), Silver Arrow (18 → 33) | Frozen Pizza Essence (23 → 9), Comedian (22 → 14), Golden Carrot (21 → 11) |
| Tax Evasion | 6 % | Robin Hood (6 → 24) | – |
| Tax Evasion Essence | 25 % | Robin Hood (23 → 38) | Instant Ramen Essence (26 → 11), Credit Card Essence (26 → 20), Golden Carrot (24 → 17) |
| Tedium Capsule | 22 % | **itself** (20 → 47), Compost Heap Essence (22 → 40), Dove (19 → 35) | Frozen Pizza Essence (22 → 2), Looting Glove Essence (21 → 3), Capsule Machine Essence (20 → 4) |
| Telescope Essence | 51 % | Dove (57 → 72), Comedian (54 → 61), Beastmaster (53 → 59) | – |
| The Tortoise and the Hare Essence | 7 % | Golden Carrot (14 → 19) | – |
| Thief | 11 % | Bounty Hunter (4 → 66), General Zaroff (9 → 68), **itself** (15 → 56) | Diver (15 → 6), Geologist (15 → 7), Comedian (15 → 7) |
| Three-Sided Die | 42 % | Gambler (27 → 41), Coal (32 → 40), Looting Glove Essence (14 → 25) | Five-Sided Die (27 → 10), General Zaroff (19 → 8), Golem (27 → 18) |
| Time Capsule | 42 % | Compost Heap Essence (43 → 58), Capsule Machine (40 → 54), Dove (41 → 52) | Frozen Pizza Essence (45 → 12), Capsule Machine Essence (42 → 12), Golden Carrot (41 → 17) |
| Time Machine | 30 % | Coal (17 → 65), Frozen Fossil (25 → 43), Diamond (21 → 32) | Hex of Destruction (28 → 21), Instant Ramen Essence (30 → 21), Chick (30 → 24) |
| Time Machine Essence | 50 % | Coal (49 → 77), Diamond (38 → 55), Frozen Fossil (48 → 63) | Golden Carrot (38 → 17), Lucky Carrot (41 → 24), Matryoshka Doll 3 (60 → 46) |
| Toddler | 51 % | Jack-o'-lantern (24 → 81), Piñata (30 → 80), General Zaroff (15 → 63) | Golem (31 → 16), Geologist (18 → 9), Diver (18 → 9) |
| Tomb | 33 % | Hooligan (27 → 53), Spirit (30 → 49), Grave Robber (25 → 44) | Recycling (23 → 10), Golden Carrot (26 → 13), Lucky Carrot (28 → 16) |
| Treasure Chest | 36 % | Magic Key (31 → 74), Pirate (30 → 66), Lockpick (30 → 61) | Mega Chest (34 → 21), Recycling (32 → 20), Cleaning Rag Essence (35 → 29) |
| Treasure Map | 24 % | Looting Glove (12 → 19), Magic Key (17 → 24), Treasure Map Essence (19 → 25) | Instant Ramen Essence (21 → 3), Lockpick Essence (15 → 9), Golden Carrot (10 → 4) |
| Triple Coins | 28 % | Triple Coins Essence (21 → 57), Coin (9 → 39), King Midas (10 → 36) | Coin on a String (17 → 7), Coin on a String Essence (18 → 10), Credit Card Essence (18 → 12) |
| Triple Coins Essence | 23 % | Triple Coins (14 → 66), King Midas (13 → 42), Coin (12 → 35) | Coin on a String (18 → 5), Coin on a String Essence (16 → 8), Coal (30 → 23) |
| Turtle | 4 % | Diver (4 → 44), Snail (32 → 56), **itself** (41 → 57) | Pearl (16 → 6) |
| Undertaker | 34 % | Spirit (30 → 61), Tomb (32 → 58), Hooligan (30 → 52) | Coal (44 → 34), Diamond (36 → 30), Comfy Pillow (23 → 17) |
| Undertaker Essence | 20 % | Undertaker (26 → 43), Tomb (21 → 35), Spirit (20 → 29) | – |
| Urn | 25 % | Hooligan (10 → 69), Grave Robber (19 → 65), Spirit (22 → 47) | Big Urn (25 → 12), General Zaroff (24 → 12), Tomb (24 → 13) |
| Very Big Symbol Bomb | 74 % | Credit Card Essence (79 → 89), Geologist (73 → 78) | Turtle (49 → 32), Hex of Destruction (70 → 57), Bee (44 → 30) |
| Very Big Symbol Bomb Essence | 82 % | Credit Card Essence (79 → 86), Golden Arrow (76 → 81) | Magpie (64 → 31), Snail (67 → 40), Bee (67 → 43) |
| Void Creature | 43 % | Shrine (43 → 63), Void Party (46 → 67), **itself** (42 → 61) | Frozen Pizza Essence (46 → 8), Looting Glove Essence (44 → 16), Golden Carrot (46 → 30) |
| Void Fruit | 42 % | **itself** (40 → 56), Chemical Seven (37 → 53), Void Party (45 → 61) | Frozen Pizza Essence (46 → 5), Looting Glove Essence (43 → 9), Golden Carrot (45 → 26) |
| Void Party | 37 % | Looting Glove (28 → 39) | Lucky Carrot (29 → 14), Lucky Cat (36 → 26), Rabbit Fluff (39 → 33) |
| Void Portal | 63 % | Hex of Destruction (48 → 58), Spirit (63 → 71), Hooligan (67 → 73) | Credit Card Essence (68 → 50), Lucky Carrot (48 → 36), Golden Arrow (53 → 43) |
| Void Portal Essence | 34 % | Hex of Destruction (24 → 34), Magpie (16 → 26) | Lucky Carrot (38 → 28), Golden Carrot (37 → 25), Big Symbol Bomb (34 → 24) |
| Void Stone | 46 % | Void Party (50 → 66), Mobius Strip (46 → 62), Dame (46 → 56) | Frozen Pizza Essence (48 → 10), Looting Glove Essence (47 → 13), Golden Carrot (50 → 32) |
| Wanted Poster | 10 % | Thief (14 → 53), Recycling (22 → 36), Bounty Hunter (10 → 19) | – |
| Wanted Poster Essence | 5 % | – | Magpie (21 → 8), Hex of Destruction (11 → 3), Bee (19 → 10) |
| Watering Can | 21 % | Compost Heap (31 → 67), Seed (33 → 54), Peach (24 → 33) | Instant Ramen Essence (26 → 10), Mine (30 → 23), Chili Powder (32 → 25) |
| Watering Can Essence | 29 % | Hex of Destruction (24 → 36), Peach (28 → 39), Compost Heap (27 → 38) | Instant Ramen Essence (30 → 14), Lucky Carrot (29 → 15), Golden Carrot (27 → 17) |
| Watermelon | 30 % | **itself** (20 → 51), Fruit Basket Essence (31 → 58), Farmer (22 → 41) | Lucky Capsule (26 → 10), Dud (44 → 24), Item Capsule (25 → 11) |
| Wealthy Capsule | 46 % | **itself** (48 → 62), Looting Glove (48 → 58), Mobius Strip (48 → 60) | Frozen Pizza Essence (49 → 13), Capsule Machine Essence (46 → 10), Looting Glove Essence (46 → 21) |
| White Pepper | 38 % | Chili Powder (26 → 41) | Instant Ramen Essence (35 → 4), Golden Carrot (25 → 13), Credit Card Essence (33 → 24) |
| White Pepper Essence | 30 % | – | Instant Ramen Essence (29 → 18), Credit Card Essence (30 → 23), Golden Carrot (27 → 17) |
| Wildcard | 80 % | – | Essence Capsule (82 → 68), Hearts (23 → 8), Wealthy Capsule (76 → 61) |
| Wine | 60 % | Dwarven Anvil (44 → 77), Bartender (41 → 72), Happy Hour (46 → 72) | Barrel of Dwarves Essence (41 → 9), Lucky Carrot (42 → 25), Golden Carrot (38 → 21) |
| Witch | 26 % | Hex of Emptiness (22 → 62), Hex of Hoarding (31 → 59), General Zaroff (19 → 46) | Recycling (21 → 7), Golem (25 → 14), Golden Carrot (25 → 15) |
| Wolf | 14 % | Quigley the Wolf Essence (6 → 48), Quigley the Wolf (6 → 44), **itself** (6 → 30) | – |
| X-ray Machine | 21 % | Miner (16 → 36), Golem (19 → 36), Cleaning Rag Essence (18 → 34) | Oyster (22 → 14), Coal (27 → 21), Bee (28 → 20) |
| X-ray Machine Essence | 48 % | Coal (50 → 69), Diamond (36 → 54), Miner (47 → 62) | Compost Heap (35 → 19), Fruit Basket Essence (46 → 30), Comedian (40 → 28) |
| Yellow Pepper | 55 % | Chili Powder (33 → 43), Tomb (45 → 52), Highlander (37 → 42) | Instant Ramen Essence (48 → 23), Credit Card Essence (45 → 31), Golden Carrot (31 → 16) |
| Yellow Pepper Essence | 21 % | – | Instant Ramen Essence (21 → 7), Golden Carrot (20 → 10), Magpie (8 → 1) |
| Zaroff's Contract | 32 % | Shrine (24 → 41), Bounty Hunter (30 → 45), Spirit (28 → 37) | Instant Ramen Essence (30 → 17), Geologist (28 → 17), Lucky Carrot (25 → 13) |
| Zaroff's Contract Essence | 14 % | General Zaroff (15 → 45), Zaroff's Contract (16 → 31), Bounty Hunter (12 → 26) | Snail (22 → 11), Clubs (21 → 11), King Midas (20 → 10) |

## Appendix: all pick rates

Pick rate at the first encounter, ordered by rarity and pick rate. The last column is the identifier in `lucky/vocab.json`.

| name | kind | rarity | pick rate | N | identifier |
|---|---|---|---|---|---|
| Coal | symbol | common | 64.7 ± 0.1 % | 194,973 | `coal` |
| Gambler | symbol | common | 55.1 ± 0.1 % | 195,070 | `gambler` |
| Milk | symbol | common | 52.1 ± 0.1 % | 195,628 | `milk` |
| Dog | symbol | common | 51.8 ± 0.1 % | 195,136 | `dog` |
| Toddler | symbol | common | 51.1 ± 0.1 % | 194,947 | `toddler` |
| Light Bulb | symbol | common | 51.1 ± 0.1 % | 195,209 | `light_bulb` |
| Three-Sided Die | symbol | common | 41.7 ± 0.1 % | 195,222 | `d3` |
| Dwarf | symbol | common | 41.0 ± 0.1 % | 195,104 | `dwarf` |
| Miner | symbol | common | 40.0 ± 0.1 % | 195,183 | `miner` |
| Bubble | symbol | common | 39.1 ± 0.1 % | 195,274 | `bubble` |
| Key | symbol | common | 36.1 ± 0.1 % | 195,107 | `key` |
| Anchor | symbol | common | 32.9 ± 0.1 % | 195,149 | `anchor` |
| Ore | symbol | common | 32.3 ± 0.1 % | 195,201 | `ore` |
| Lockbox | symbol | common | 30.0 ± 0.1 % | 195,278 | `lockbox` |
| Present | symbol | common | 29.3 ± 0.1 % | 195,328 | `present` |
| Monkey | symbol | common | 28.9 ± 0.1 % | 195,314 | `monkey` |
| Egg | symbol | common | 26.2 ± 0.1 % | 195,698 | `egg` |
| Urn | symbol | common | 25.1 ± 0.1 % | 195,209 | `urn` |
| Beer | symbol | common | 24.8 ± 0.1 % | 195,709 | `beer` |
| Goldfish | symbol | common | 24.3 ± 0.1 % | 195,440 | `goldfish` |
| Shiny Pebble | symbol | common | 22.0 ± 0.1 % | 195,421 | `shiny_pebble` |
| Candy | symbol | common | 19.6 ± 0.1 % | 195,738 | `candy` |
| Bounty Hunter | symbol | common | 14.0 ± 0.1 % | 195,371 | `bounty_hunter` |
| Cheese | symbol | common | 12.5 ± 0.1 % | 195,705 | `cheese` |
| Cat | symbol | common | 11.6 ± 0.1 % | 195,860 | `cat` |
| Mouse | symbol | common | 11.3 ± 0.1 % | 195,433 | `mouse` |
| Banana | symbol | common | 11.0 ± 0.1 % | 195,593 | `banana` |
| Crab | symbol | common | 7.1 ± 0.1 % | 195,417 | `crab` |
| Owl | symbol | common | 6.8 ± 0.1 % | 195,510 | `owl` |
| Crow | symbol | common | 6.3 ± 0.1 % | 195,437 | `crow` |
| Banana Peel | symbol | common | 6.0 ± 0.1 % | 195,217 | `banana_peel` |
| Coin | symbol | common | 5.3 ± 0.1 % | 195,572 | `coin` |
| Seed | symbol | common | 5.0 ± 0.0 % | 195,250 | `seed` |
| Pearl | symbol | common | 4.6 ± 0.0 % | 195,279 | `pearl` |
| Cultist | symbol | common | 4.0 ± 0.0 % | 195,367 | `cultist` |
| Turtle | symbol | common | 4.0 ± 0.0 % | 195,488 | `turtle` |
| Goose | symbol | common | 3.9 ± 0.0 % | 195,411 | `goose` |
| Bee | symbol | common | 3.8 ± 0.0 % | 195,482 | `bee` |
| Oyster | symbol | common | 3.7 ± 0.0 % | 195,514 | `oyster` |
| Cherry | symbol | common | 2.7 ± 0.0 % | 195,769 | `cherry` |
| Snail | symbol | common | 2.4 ± 0.0 % | 195,496 | `snail` |
| Flower | symbol | common | 0.9 ± 0.0 % | 195,112 | `flower` |
| Magpie | symbol | common | 0.8 ± 0.0 % | 195,576 | `magpie` |
| Removal Capsule | symbol | uncommon | 76.4 ± 0.1 % | 176,385 | `removal_capsule` |
| Essence Capsule | symbol | uncommon | 73.4 ± 0.1 % | 176,475 | `essence_capsule` |
| Lucky Capsule | symbol | uncommon | 70.3 ± 0.1 % | 176,428 | `rarity_capsule` |
| Bronze Arrow | symbol | uncommon | 67.2 ± 0.1 % | 176,479 | `bronze_arrow` |
| Hustling Capsule | symbol | uncommon | 62.0 ± 0.1 % | 176,268 | `hustler` |
| Wine | symbol | uncommon | 60.2 ± 0.1 % | 178,643 | `wine` |
| Item Capsule | symbol | uncommon | 58.9 ± 0.1 % | 176,196 | `item_capsule` |
| Reroll Capsule | symbol | uncommon | 58.6 ± 0.1 % | 175,883 | `reroll_capsule` |
| Chemical Seven | symbol | uncommon | 55.3 ± 0.1 % | 178,825 | `chemical_seven` |
| Hooligan | symbol | uncommon | 52.0 ± 0.1 % | 176,178 | `hooligan` |
| Wealthy Capsule | symbol | uncommon | 46.0 ± 0.1 % | 176,550 | `lucky_capsule` |
| Void Stone | symbol | uncommon | 46.0 ± 0.1 % | 176,702 | `void_stone` |
| Big Urn | symbol | uncommon | 45.4 ± 0.1 % | 175,914 | `big_urn` |
| Buffing Capsule | symbol | uncommon | 45.4 ± 0.1 % | 176,600 | `buffing_powder` |
| Five-Sided Die | symbol | uncommon | 44.9 ± 0.1 % | 175,942 | `d5` |
| Rabbit Fluff | symbol | uncommon | 43.7 ± 0.1 % | 174,159 | `rabbit_fluff` |
| Void Creature | symbol | uncommon | 43.4 ± 0.1 % | 177,360 | `void_creature` |
| Time Capsule | symbol | uncommon | 42.2 ± 0.1 % | 176,498 | `time_capsule` |
| Void Fruit | symbol | uncommon | 41.7 ± 0.1 % | 178,790 | `void_fruit` |
| Bar of Soap | symbol | uncommon | 41.7 ± 0.1 % | 176,045 | `bar_of_soap` |
| Rabbit | symbol | uncommon | 34.8 ± 0.1 % | 176,860 | `rabbit` |
| Jellyfish | symbol | uncommon | 33.6 ± 0.1 % | 177,470 | `jellyfish` |
| Target | symbol | uncommon | 33.1 ± 0.1 % | 176,532 | `target` |
| Big Ore | symbol | uncommon | 32.4 ± 0.1 % | 176,090 | `big_ore` |
| Coconut Half | symbol | uncommon | 31.8 ± 0.1 % | 178,512 | `coconut_half` |
| Hex of Destruction | symbol | uncommon | 31.2 ± 0.1 % | 176,481 | `hex_of_destruction` |
| Coconut | symbol | uncommon | 30.2 ± 0.1 % | 176,307 | `coconut` |
| Matryoshka Doll 1 | symbol | uncommon | 27.6 ± 0.1 % | 176,714 | `matryoshka_doll_1` |
| Piñata | symbol | uncommon | 27.1 ± 0.1 % | 176,067 | `pinata` |
| Safe | symbol | uncommon | 27.1 ± 0.1 % | 176,242 | `safe` |
| Golem | symbol | uncommon | 25.6 ± 0.1 % | 176,047 | `golem` |
| Hex of Draining | symbol | uncommon | 25.5 ± 0.1 % | 176,246 | `hex_of_draining` |
| Tedium Capsule | symbol | uncommon | 21.8 ± 0.1 % | 176,429 | `tedium_capsule` |
| Hex of Hoarding | symbol | uncommon | 17.5 ± 0.1 % | 176,169 | `hex_of_hoarding` |
| Bear | symbol | uncommon | 17.4 ± 0.1 % | 177,342 | `bear` |
| Orange | symbol | uncommon | 17.3 ± 0.1 % | 178,787 | `orange` |
| Sapphire | symbol | uncommon | 16.3 ± 0.1 % | 176,386 | `sapphire` |
| Pufferfish | symbol | uncommon | 15.7 ± 0.1 % | 177,295 | `pufferfish` |
| Ninja | symbol | uncommon | 15.0 ± 0.1 % | 176,365 | `ninja` |
| Sand Dollar | symbol | uncommon | 14.7 ± 0.1 % | 177,160 | `sand_dollar` |
| Wolf | symbol | uncommon | 14.4 ± 0.1 % | 177,323 | `wolf` |
| Peach | symbol | uncommon | 13.5 ± 0.1 % | 178,717 | `peach` |
| Sloth | symbol | uncommon | 12.0 ± 0.1 % | 177,082 | `sloth` |
| Thief | symbol | uncommon | 11.2 ± 0.1 % | 176,380 | `thief` |
| Billionaire | symbol | uncommon | 10.3 ± 0.1 % | 176,520 | `billionaire` |
| Rain | symbol | uncommon | 8.4 ± 0.1 % | 176,795 | `rain` |
| Hex of Midas | symbol | uncommon | 7.6 ± 0.1 % | 176,350 | `hex_of_midas` |
| Hex of Tedium | symbol | uncommon | 7.0 ± 0.1 % | 176,604 | `hex_of_tedium` |
| Chick | symbol | uncommon | 6.8 ± 0.1 % | 177,492 | `chick` |
| Hex of Thievery | symbol | uncommon | 5.4 ± 0.1 % | 176,320 | `hex_of_thievery` |
| Hex of Emptiness | symbol | uncommon | 2.3 ± 0.0 % | 176,559 | `hex_of_emptiness` |
| Spades | symbol | uncommon | 2.0 ± 0.0 % | 176,856 | `spades` |
| Hearts | symbol | uncommon | 1.9 ± 0.0 % | 176,725 | `hearts` |
| Clubs | symbol | uncommon | 1.7 ± 0.0 % | 176,779 | `clubs` |
| Diamonds | symbol | uncommon | 1.1 ± 0.0 % | 176,792 | `diamonds` |
| Silver Arrow | symbol | rare | 82.3 ± 0.1 % | 109,623 | `silver_arrow` |
| Comedian | symbol | rare | 56.1 ± 0.1 % | 114,937 | `comedian` |
| Dame | symbol | rare | 55.2 ± 0.2 % | 108,613 | `dame` |
| Geologist | symbol | rare | 54.2 ± 0.2 % | 108,619 | `archaeologist` |
| Beastmaster | symbol | rare | 49.8 ± 0.2 % | 108,322 | `beastmaster` |
| Diver | symbol | rare | 48.8 ± 0.2 % | 108,207 | `diver` |
| Chef | symbol | rare | 43.0 ± 0.2 % | 108,737 | `chef` |
| Magic Key | symbol | rare | 40.0 ± 0.1 % | 108,570 | `magic_key` |
| General Zaroff | symbol | rare | 38.6 ± 0.1 % | 109,291 | `general_zaroff` |
| Robin Hood | symbol | rare | 37.2 ± 0.1 % | 108,469 | `robin_hood` |
| Treasure Chest | symbol | rare | 36.5 ± 0.1 % | 108,717 | `treasure_chest` |
| Moon | symbol | rare | 35.0 ± 0.1 % | 108,286 | `moon` |
| Mine | symbol | rare | 34.3 ± 0.1 % | 109,050 | `mine` |
| Tomb | symbol | rare | 33.1 ± 0.1 % | 108,504 | `tomb` |
| Farmer | symbol | rare | 32.3 ± 0.1 % | 108,506 | `farmer` |
| Mrs. Fruit | symbol | rare | 30.7 ± 0.1 % | 108,552 | `mrs_fruit` |
| Amethyst | symbol | rare | 28.0 ± 0.1 % | 108,322 | `amethyst` |
| Dove | symbol | rare | 27.5 ± 0.1 % | 109,128 | `dove` |
| Witch | symbol | rare | 26.3 ± 0.1 % | 108,162 | `witch` |
| Bartender | symbol | rare | 24.3 ± 0.1 % | 108,718 | `bartender` |
| Spirit | symbol | rare | 22.5 ± 0.1 % | 108,523 | `spirit` |
| Golden Egg | symbol | rare | 22.4 ± 0.1 % | 108,847 | `golden_egg` |
| Frozen Fossil | symbol | rare | 21.6 ± 0.1 % | 108,376 | `frozen_fossil` |
| Joker | symbol | rare | 19.3 ± 0.1 % | 108,167 | `joker` |
| Beehive | symbol | rare | 18.9 ± 0.1 % | 108,393 | `beehive` |
| Cow | symbol | rare | 18.6 ± 0.1 % | 109,091 | `cow` |
| Pear | symbol | rare | 18.4 ± 0.1 % | 109,120 | `pear` |
| Honey | symbol | rare | 16.9 ± 0.1 % | 108,844 | `honey` |
| Ruby | symbol | rare | 16.1 ± 0.1 % | 108,377 | `ruby` |
| Martini | symbol | rare | 15.9 ± 0.1 % | 108,599 | `martini` |
| Apple | symbol | rare | 15.6 ± 0.1 % | 109,010 | `apple` |
| Strawberry | symbol | rare | 15.3 ± 0.1 % | 109,250 | `strawberry` |
| Emerald | symbol | rare | 14.9 ± 0.1 % | 108,308 | `emerald` |
| Card Shark | symbol | rare | 14.6 ± 0.1 % | 108,210 | `card_shark` |
| King Midas | symbol | rare | 13.0 ± 0.1 % | 108,720 | `king_midas` |
| Omelette | symbol | rare | 12.3 ± 0.1 % | 108,736 | `omelette` |
| Sun | symbol | rare | 9.6 ± 0.1 % | 108,209 | `sun` |
| Chicken | symbol | rare | 9.4 ± 0.1 % | 108,972 | `chicken` |
| Golden Arrow | symbol | very rare | 86.1 ± 0.2 % | 47,390 | `golden_arrow` |
| Wildcard | symbol | very rare | 79.9 ± 0.2 % | 47,364 | `wildcard` |
| Mega Chest | symbol | very rare | 64.0 ± 0.2 % | 47,202 | `mega_chest` |
| Diamond | symbol | very rare | 61.6 ± 0.2 % | 47,151 | `diamond` |
| Highlander | symbol | very rare | 42.6 ± 0.2 % | 46,462 | `highlander` |
| Pirate | symbol | very rare | 41.9 ± 0.2 % | 46,628 | `pirate` |
| Midas Bomb | symbol | very rare | 40.5 ± 0.2 % | 46,819 | `midas_bomb` |
| Eldritch Creature | symbol | very rare | 40.4 ± 0.2 % | 47,712 | `eldritch_beast` |
| Watermelon | symbol | very rare | 30.5 ± 0.2 % | 48,200 | `watermelon` |
| Green Pepper | item | common | 70.3 ± 0.2 % | 87,603 | `green_pepper` |
| Dwarven Anvil | item | common | 64.9 ± 0.2 % | 90,056 | `dwarven_anvil` |
| Yellow Pepper | item | common | 55.0 ± 0.2 % | 90,405 | `yellow_pepper` |
| Purple Pepper | item | common | 53.4 ± 0.2 % | 90,714 | `purple_pepper` |
| Lunchbox | item | common | 50.6 ± 0.2 % | 90,808 | `lunchbox` |
| Lucky Cat | item | common | 47.8 ± 0.2 % | 90,526 | `lucky_cat` |
| Kyle the Kernite | item | common | 44.1 ± 0.2 % | 90,634 | `kyle_the_kernite` |
| Pool Ball | item | common | 43.3 ± 0.2 % | 58,470 | `pool_ball` |
| Brown Pepper | item | common | 42.2 ± 0.2 % | 90,638 | `brown_pepper` |
| Ricky the Banana | item | common | 41.1 ± 0.2 % | 90,715 | `ricky_the_banana` |
| Jack-o'-lantern | item | common | 40.4 ± 0.2 % | 90,447 | `jackolantern` |
| Oswald the Monkey | item | common | 38.9 ± 0.2 % | 90,662 | `oswald_the_monkey` |
| White Pepper | item | common | 38.3 ± 0.2 % | 90,494 | `white_pepper` |
| Grave Robber | item | common | 38.2 ± 0.2 % | 90,623 | `grave_robber` |
| Pizza the Cat | item | common | 38.0 ± 0.2 % | 90,187 | `pizza_the_cat` |
| Small Symbol Bomb | item | common | 37.8 ± 0.2 % | 90,974 | `symbol_bomb_small` |
| Adoption Papers | item | common | 33.8 ± 0.2 % | 90,932 | `adoption_papers` |
| Happy Hour | item | common | 32.3 ± 0.2 % | 90,833 | `happy_hour` |
| Black Pepper | item | common | 32.0 ± 0.2 % | 90,538 | `black_pepper` |
| Lockpick | item | common | 31.3 ± 0.2 % | 90,330 | `lockpick` |
| Quigley the Wolf | item | common | 30.0 ± 0.2 % | 90,707 | `quigley_the_wolf` |
| Egg Carton | item | common | 29.5 ± 0.2 % | 90,570 | `egg_carton` |
| Fish Tank | item | common | 29.4 ± 0.2 % | 90,619 | `fish_bowl` |
| Nori the Rabbit | item | common | 29.3 ± 0.2 % | 90,669 | `nori_the_rabbit` |
| Birdhouse | item | common | 27.1 ± 0.1 % | 90,960 | `birdhouse` |
| Gray Pepper | item | common | 26.3 ± 0.1 % | 90,487 | `gray_pepper` |
| Pink Pepper | item | common | 25.9 ± 0.1 % | 90,743 | `pink_pepper` |
| Treasure Map | item | common | 23.7 ± 0.1 % | 90,695 | `treasure_map` |
| Watering Can | item | common | 20.9 ± 0.1 % | 91,089 | `watering_can` |
| Swear Jar | item | common | 19.4 ± 0.1 % | 90,940 | `swear_jar` |
| Lime Pepper | item | common | 18.8 ± 0.1 % | 90,312 | `lime_pepper` |
| Cyan Pepper | item | common | 18.4 ± 0.1 % | 90,235 | `cyan_pepper` |
| Checkered Flag | item | common | 16.5 ± 0.1 % | 90,990 | `checkered_flag` |
| Frying Pan | item | common | 16.4 ± 0.1 % | 90,775 | `frying_pan` |
| Mining Pick | item | common | 16.3 ± 0.1 % | 85,569 | `mining_pick` |
| Blue Pepper | item | common | 15.9 ± 0.1 % | 90,900 | `blue_pepper` |
| Reroll | item | common | 14.5 ± 0.1 % | 90,784 | `reroll` |
| Maxwell the Bear | item | common | 11.1 ± 0.1 % | 90,536 | `maxwell_the_bear` |
| Lucky Seven | item | common | 10.6 ± 0.1 % | 65,678 | `lucky_seven` |
| Wanted Poster | item | common | 10.4 ± 0.1 % | 90,453 | `wanted_poster` |
| Shedding Season | item | common | 9.4 ± 0.1 % | 91,063 | `shedding_season` |
| 5th Ace | item | common | 6.0 ± 0.1 % | 90,417 | `fifth_ace` |
| Tax Evasion | item | common | 5.7 ± 0.1 % | 90,638 | `tax_evasion` |
| Guillotine | item | common | 5.5 ± 0.1 % | 90,391 | `guillotine` |
| Rain Cloud | item | common | 4.4 ± 0.1 % | 90,901 | `rain_cloud` |
| Black Suits | item | common | 2.0 ± 0.0 % | 90,718 | `blue_suits` |
| Red Pepper | item | common | 1.6 ± 0.0 % | 90,714 | `red_pepper` |
| Ninja and Mouse | item | common | 1.6 ± 0.0 % | 90,816 | `ninja_and_mouse` |
| The Tortoise and the Hare | item | common | 1.1 ± 0.0 % | 90,894 | `turtle_and_rabbit` |
| Red Suits | item | common | 1.1 ± 0.0 % | 90,591 | `red_suits` |
| Cardboard Box | item | uncommon | 73.1 ± 0.2 % | 73,556 | `cardboard_box` |
| Rusty Gear | item | uncommon | 70.7 ± 0.2 % | 73,796 | `rusty_gear` |
| Big Symbol Bomb | item | uncommon | 65.6 ± 0.2 % | 74,333 | `symbol_bomb_big` |
| Piggy Bank | item | uncommon | 62.4 ± 0.2 % | 74,073 | `piggy_bank` |
| Cleaning Rag | item | uncommon | 59.9 ± 0.2 % | 73,766 | `cleaning_rag` |
| Quantum Symbol Bomb | item | uncommon | 58.9 ± 0.2 % | 71,055 | `symbol_bomb_quantum` |
| Barrel of Dwarves | item | uncommon | 53.6 ± 0.2 % | 74,227 | `barrel_o_dwarves` |
| Horseshoe | item | uncommon | 52.3 ± 0.2 % | 73,944 | `horseshoe` |
| Dark Humor | item | uncommon | 49.1 ± 0.2 % | 73,499 | `dark_humor` |
| Coin on a String | item | uncommon | 47.5 ± 0.2 % | 73,696 | `coin_on_a_string` |
| Looting Glove | item | uncommon | 46.8 ± 0.2 % | 74,146 | `looting_glove` |
| Fruit Basket | item | uncommon | 45.7 ± 0.2 % | 73,794 | `fruit_basket` |
| Black Cat | item | uncommon | 45.6 ± 0.2 % | 73,399 | `black_cat` |
| Comfy Pillow | item | uncommon | 44.0 ± 0.2 % | 74,037 | `comfy_pillow` |
| Shrine | item | uncommon | 41.8 ± 0.2 % | 73,816 | `shrine` |
| Lemon | item | uncommon | 40.7 ± 0.2 % | 74,127 | `lemon` |
| Zaroff's Contract | item | uncommon | 31.9 ± 0.2 % | 73,830 | `zaroffs_contract` |
| Time Machine | item | uncommon | 29.8 ± 0.2 % | 74,060 | `time_machine` |
| Triple Coins | item | uncommon | 27.6 ± 0.2 % | 73,894 | `triple_coins` |
| Lefty the Rabbit | item | uncommon | 22.4 ± 0.2 % | 74,126 | `lefty_the_rabbit` |
| Compost Heap | item | uncommon | 21.5 ± 0.2 % | 74,036 | `compost_heap` |
| Conveyor Belt | item | uncommon | 21.1 ± 0.1 % | 74,089 | `conveyor_belt` |
| X-ray Machine | item | uncommon | 21.0 ± 0.1 % | 74,305 | `x_ray_machine` |
| Ritual Candle | item | uncommon | 18.1 ± 0.1 % | 73,871 | `ritual_candle` |
| Lint Roller | item | uncommon | 14.5 ± 0.1 % | 74,190 | `lint_roller` |
| Fertilizer | item | uncommon | 13.2 ± 0.1 % | 73,618 | `fertilizer` |
| Goldilocks | item | uncommon | 12.2 ± 0.1 % | 74,101 | `goldilocks` |
| Flush | item | uncommon | 11.7 ± 0.1 % | 74,097 | `flush` |
| Cursed Katana | item | uncommon | 5.5 ± 0.1 % | 74,205 | `cursed_katana` |
| Shattered Mirror | item | uncommon | 5.3 ± 0.1 % | 73,633 | `shattered_mirror` |
| Devil's Deal | item | rare | 97.0 ± 0.1 % | 15,267 | `devils_deal` |
| Booster Pack | item | rare | 74.2 ± 0.4 % | 15,329 | `booster_pack` |
| Very Big Symbol Bomb | item | rare | 73.5 ± 0.4 % | 15,414 | `symbol_bomb_very_big` |
| Protractor | item | rare | 69.0 ± 0.4 % | 15,319 | `protractor` |
| Swapping Device | item | rare | 68.6 ± 0.4 % | 15,362 | `swapping_device` |
| Lucky Carrot | item | rare | 66.9 ± 0.4 % | 15,313 | `lucky_carrot` |
| Quiver | item | rare | 64.5 ± 0.4 % | 15,187 | `quiver` |
| Capsule Machine | item | rare | 64.4 ± 0.4 % | 15,200 | `capsule_machine` |
| Void Portal | item | rare | 63.0 ± 0.4 % | 15,449 | `void_portal` |
| Dishwasher | item | rare | 62.0 ± 0.4 % | 15,108 | `dishwasher` |
| Anthropology Degree | item | rare | 59.7 ± 0.4 % | 15,346 | `anthropology_degree` |
| Instant Ramen | item | rare | 59.5 ± 0.4 % | 14,985 | `bag_of_holding` |
| Oil Can | item | rare | 56.5 ± 0.4 % | 15,311 | `oil_can` |
| Chili Powder | item | rare | 55.2 ± 0.4 % | 15,434 | `chili_powder` |
| Bowling Ball | item | rare | 51.4 ± 0.4 % | 15,274 | `bowling_ball` |
| Void Party | item | rare | 37.1 ± 0.4 % | 15,220 | `void_party` |
| Undertaker | item | rare | 34.5 ± 0.4 % | 15,120 | `undertaker` |
| Coffee | item | rare | 27.4 ± 0.4 % | 15,196 | `coffee` |
| Clear Sky | item | rare | 26.5 ± 0.4 % | 15,248 | `clear_sky` |
| Holy Water | item | rare | 26.0 ± 0.4 % | 15,320 | `holy_water` |
| Chicken Coop | item | rare | 25.4 ± 0.4 % | 15,428 | `chicken_coop` |
| Lucky Dice | item | rare | 24.3 ± 0.3 % | 15,136 | `lucky_dice` |
| Sunglasses | item | rare | 19.2 ± 0.3 % | 15,466 | `sunglasses` |
| Recycling | item | very rare | 71.9 ± 0.5 % | 9,478 | `recycling` |
| Frozen Pizza | item | very rare | 70.9 ± 0.5 % | 9,564 | `frozen_pizza` |
| Telescope | item | very rare | 69.1 ± 0.5 % | 9,510 | `telescope` |
| Golden Carrot | item | very rare | 67.5 ± 0.5 % | 9,528 | `golden_carrot` |
| Copycat | item | very rare | 64.3 ± 0.5 % | 9,490 | `copycat` |
| Credit Card | item | very rare | 62.5 ± 0.5 % | 9,615 | `credit_card` |
| Mobius Strip | item | very rare | 55.3 ± 0.5 % | 9,617 | `mobius_strip` |
| Popsicle | item | very rare | 55.1 ± 0.5 % | 9,406 | `popsicle` |
| Four-leaf Clover | item | very rare | 54.1 ± 0.5 % | 9,660 | `four_leaf_clover` |
| Ancient Lizard Blade | item | very rare | 49.4 ± 0.5 % | 9,495 | `ancient_lizard_blade` |
| Credit Card Essence | essence | essence | 82.4 ± 0.2 % | 38,151 | `credit_card_essence` |
| Very Big Symbol Bomb Essence | essence | essence | 81.5 ± 0.2 % | 38,337 | `symbol_bomb_very_big_essence` |
| Big Symbol Bomb Essence | essence | essence | 76.3 ± 0.2 % | 38,616 | `symbol_bomb_big_essence` |
| Cardboard Box Essence | essence | essence | 74.6 ± 0.2 % | 38,626 | `cardboard_box_essence` |
| Swapping Device Essence | essence | essence | 73.0 ± 0.2 % | 38,609 | `swapping_device_essence` |
| Booster Pack Essence | essence | essence | 71.5 ± 0.2 % | 38,343 | `booster_pack_essence` |
| Recycling Essence | essence | essence | 71.3 ± 0.2 % | 38,521 | `recycling_essence` |
| Instant Ramen Essence | essence | essence | 68.6 ± 0.2 % | 38,501 | `bag_of_holding_essence` |
| Oil Can Essence | essence | essence | 66.1 ± 0.2 % | 38,510 | `oil_can_essence` |
| Coffee Essence | essence | essence | 65.6 ± 0.2 % | 38,133 | `coffee_essence` |
| Cleaning Rag Essence | essence | essence | 64.6 ± 0.2 % | 38,888 | `cleaning_rag_essence` |
| Dishwasher Essence | essence | essence | 64.3 ± 0.2 % | 36,853 | `dishwasher_essence` |
| Frozen Pizza Essence | essence | essence | 61.7 ± 0.2 % | 38,384 | `frozen_pizza_essence` |
| Lemon Essence | essence | essence | 61.6 ± 0.2 % | 38,952 | `lemon_essence` |
| Capsule Machine Essence | essence | essence | 61.0 ± 0.2 % | 38,311 | `capsule_machine_essence` |
| Quantum Symbol Bomb Essence | essence | essence | 58.7 ± 0.3 % | 38,540 | `symbol_bomb_quantum_essence` |
| Small Symbol Bomb Essence | essence | essence | 57.9 ± 0.3 % | 38,689 | `symbol_bomb_small_essence` |
| Popsicle Essence | essence | essence | 53.4 ± 0.3 % | 38,470 | `popsicle_essence` |
| Golden Carrot Essence | essence | essence | 53.3 ± 0.3 % | 39,053 | `golden_carrot_essence` |
| Rusty Gear Essence | essence | essence | 51.6 ± 0.3 % | 38,436 | `rusty_gear_essence` |
| Telescope Essence | essence | essence | 50.7 ± 0.3 % | 38,628 | `telescope_essence` |
| Lucky Carrot Essence | essence | essence | 50.7 ± 0.3 % | 38,920 | `lucky_carrot_essence` |
| Time Machine Essence | essence | essence | 49.6 ± 0.3 % | 38,445 | `time_machine_essence` |
| Chili Powder Essence | essence | essence | 49.1 ± 0.3 % | 38,615 | `chili_powder_essence` |
| X-ray Machine Essence | essence | essence | 48.0 ± 0.3 % | 38,664 | `x_ray_machine_essence` |
| Bowling Ball Essence | essence | essence | 46.9 ± 0.3 % | 38,439 | `bowling_ball_essence` |
| Four-leaf Clover Essence | essence | essence | 45.6 ± 0.3 % | 38,533 | `four_leaf_clover_essence` |
| Horseshoe Essence | essence | essence | 44.2 ± 0.3 % | 38,848 | `horseshoe_essence` |
| Purple Pepper Essence | essence | essence | 42.9 ± 0.3 % | 38,671 | `purple_pepper_essence` |
| Looting Glove Essence | essence | essence | 42.7 ± 0.3 % | 38,304 | `looting_glove_essence` |
| Compost Heap Essence | essence | essence | 41.5 ± 0.3 % | 38,533 | `compost_heap_essence` |
| Kyle the Kernite Essence | essence | essence | 41.3 ± 0.3 % | 38,450 | `kyle_the_kernite_essence` |
| Oswald the Monkey Essence | essence | essence | 39.5 ± 0.2 % | 38,395 | `oswald_the_monkey_essence` |
| Dwarven Anvil Essence | essence | essence | 38.4 ± 0.2 % | 38,725 | `dwarven_anvil_essence` |
| Lockpick Essence | essence | essence | 38.1 ± 0.2 % | 38,600 | `lockpick_essence` |
| Coin on a String Essence | essence | essence | 37.7 ± 0.2 % | 38,731 | `coin_on_a_string_essence` |
| Protractor Essence | essence | essence | 37.3 ± 0.2 % | 38,607 | `protractor_essence` |
| Fruit Basket Essence | essence | essence | 37.0 ± 0.2 % | 38,549 | `fruit_basket_essence` |
| Quiver Essence | essence | essence | 36.8 ± 0.2 % | 38,912 | `quiver_essence` |
| Green Pepper Essence | essence | essence | 35.0 ± 0.2 % | 38,604 | `green_pepper_essence` |
| Comfy Pillow Essence | essence | essence | 35.0 ± 0.2 % | 38,459 | `comfy_pillow_essence` |
| Void Portal Essence | essence | essence | 33.8 ± 0.2 % | 38,362 | `void_portal_essence` |
| Lefty the Rabbit Essence | essence | essence | 33.2 ± 0.2 % | 38,422 | `lefty_the_rabbit_essence` |
| Gray Pepper Essence | essence | essence | 32.6 ± 0.2 % | 38,766 | `gray_pepper_essence` |
| Treasure Map Essence | essence | essence | 32.6 ± 0.2 % | 38,510 | `treasure_map_essence` |
| Lime Pepper Essence | essence | essence | 31.3 ± 0.2 % | 38,934 | `lime_pepper_essence` |
| Checkered Flag Essence | essence | essence | 30.5 ± 0.2 % | 38,580 | `checkered_flag_essence` |
| Pool Ball Essence | essence | essence | 30.5 ± 0.2 % | 38,510 | `pool_ball_essence` |
| White Pepper Essence | essence | essence | 30.1 ± 0.2 % | 38,891 | `white_pepper_essence` |
| Watering Can Essence | essence | essence | 29.2 ± 0.2 % | 38,847 | `watering_can_essence` |
| Frying Pan Essence | essence | essence | 29.1 ± 0.2 % | 38,453 | `frying_pan_essence` |
| Devil's Deal Essence | essence | essence | 29.1 ± 0.2 % | 38,584 | `devils_deal_essence` |
| Piggy Bank Essence | essence | essence | 28.3 ± 0.2 % | 38,631 | `piggy_bank_essence` |
| Quigley the Wolf Essence | essence | essence | 27.7 ± 0.2 % | 38,353 | `quigley_the_wolf_essence` |
| Jack-o'-lantern Essence | essence | essence | 27.7 ± 0.2 % | 38,605 | `jackolantern_essence` |
| Mobius Strip Essence | essence | essence | 26.6 ± 0.2 % | 38,514 | `mobius_strip_essence` |
| Lint Roller Essence | essence | essence | 26.5 ± 0.2 % | 38,421 | `lint_roller_essence` |
| Tax Evasion Essence | essence | essence | 25.1 ± 0.2 % | 38,423 | `tax_evasion_essence` |
| Pink Pepper Essence | essence | essence | 24.9 ± 0.2 % | 38,668 | `pink_pepper_essence` |
| Cyan Pepper Essence | essence | essence | 24.8 ± 0.2 % | 38,297 | `cyan_pepper_essence` |
| Anthropology Degree Essence | essence | essence | 23.6 ± 0.2 % | 38,370 | `anthropology_degree_essence` |
| Blue Pepper Essence | essence | essence | 23.0 ± 0.2 % | 38,662 | `blue_pepper_essence` |
| Grave Robber Essence | essence | essence | 22.8 ± 0.2 % | 38,311 | `grave_robber_essence` |
| Triple Coins Essence | essence | essence | 22.6 ± 0.2 % | 38,860 | `triple_coins_essence` |
| Pizza the Cat Essence | essence | essence | 20.9 ± 0.2 % | 38,458 | `pizza_the_cat_essence` |
| Yellow Pepper Essence | essence | essence | 20.6 ± 0.2 % | 38,475 | `yellow_pepper_essence` |
| Undertaker Essence | essence | essence | 20.4 ± 0.2 % | 38,446 | `undertaker_essence` |
| Nori the Rabbit Essence | essence | essence | 20.0 ± 0.2 % | 38,480 | `nori_the_rabbit_essence` |
| Fish Tank Essence | essence | essence | 19.9 ± 0.2 % | 38,765 | `fish_bowl_essence` |
| Swear Jar Essence | essence | essence | 19.7 ± 0.2 % | 38,490 | `swear_jar_essence` |
| Lucky Dice Essence | essence | essence | 19.2 ± 0.2 % | 38,920 | `lucky_dice_essence` |
| Happy Hour Essence | essence | essence | 18.1 ± 0.2 % | 38,630 | `happy_hour_essence` |
| Shedding Season Essence | essence | essence | 18.1 ± 0.2 % | 38,763 | `shedding_season_essence` |
| Barrel of Dwarves Essence | essence | essence | 17.9 ± 0.2 % | 38,702 | `barrel_o_dwarves_essence` |
| Lunchbox Essence | essence | essence | 17.7 ± 0.2 % | 38,836 | `lunchbox_essence` |
| Mining Pick Essence | essence | essence | 17.1 ± 0.2 % | 38,462 | `mining_pick_essence` |
| Egg Carton Essence | essence | essence | 16.7 ± 0.2 % | 38,600 | `egg_carton_essence` |
| Fertilizer Essence | essence | essence | 16.0 ± 0.2 % | 38,287 | `fertilizer_essence` |
| Black Pepper Essence | essence | essence | 15.8 ± 0.2 % | 38,858 | `black_pepper_essence` |
| Maxwell the Bear Essence | essence | essence | 15.7 ± 0.2 % | 38,685 | `maxwell_the_bear_essence` |
| Birdhouse Essence | essence | essence | 15.3 ± 0.2 % | 38,525 | `birdhouse_essence` |
| Reroll Essence | essence | essence | 15.2 ± 0.2 % | 38,852 | `reroll_essence` |
| Lucky Seven Essence | essence | essence | 15.1 ± 0.2 % | 38,589 | `lucky_seven_essence` |
| Ricky the Banana Essence | essence | essence | 14.7 ± 0.2 % | 38,658 | `ricky_the_banana_essence` |
| Conveyor Belt Essence | essence | essence | 13.9 ± 0.2 % | 38,997 | `conveyor_belt_essence` |
| Zaroff's Contract Essence | essence | essence | 13.8 ± 0.2 % | 38,380 | `zaroffs_contract_essence` |
| Ancient Lizard Blade Essence | essence | essence | 13.3 ± 0.2 % | 38,589 | `ancient_lizard_blade_essence` |
| Shattered Mirror Essence | essence | essence | 12.2 ± 0.2 % | 38,506 | `shattered_mirror_essence` |
| Brown Pepper Essence | essence | essence | 12.2 ± 0.2 % | 38,693 | `brown_pepper_essence` |
| Rain Cloud Essence | essence | essence | 11.7 ± 0.2 % | 38,862 | `rain_cloud_essence` |
| Lucky Cat Essence | essence | essence | 11.2 ± 0.2 % | 38,658 | `lucky_cat_essence` |
| Dark Humor Essence | essence | essence | 10.8 ± 0.2 % | 38,581 | `dark_humor_essence` |
| Black Suits Essence | essence | essence | 9.8 ± 0.2 % | 38,703 | `blue_suits_essence` |
| Ritual Candle Essence | essence | essence | 8.8 ± 0.1 % | 38,791 | `ritual_candle_essence` |
| Chicken Coop Essence | essence | essence | 8.5 ± 0.1 % | 38,992 | `chicken_coop_essence` |
| Clear Sky Essence | essence | essence | 8.5 ± 0.1 % | 38,790 | `clear_sky_essence` |
| Holy Water Essence | essence | essence | 8.1 ± 0.1 % | 38,492 | `holy_water_essence` |
| Goldilocks Essence | essence | essence | 8.1 ± 0.1 % | 38,416 | `goldilocks_essence` |
| Red Suits Essence | essence | essence | 7.2 ± 0.1 % | 38,584 | `red_suits_essence` |
| The Tortoise and the Hare Essence | essence | essence | 7.0 ± 0.1 % | 38,643 | `turtle_and_rabbit_essence` |
| Shrine Essence | essence | essence | 6.9 ± 0.1 % | 38,764 | `shrine_essence` |
| Adoption Papers Essence | essence | essence | 6.5 ± 0.1 % | 38,470 | `adoption_papers_essence` |
| Copycat Essence | essence | essence | 6.4 ± 0.1 % | 38,870 | `copycat_essence` |
| 5th Ace Essence | essence | essence | 5.9 ± 0.1 % | 38,427 | `fifth_ace_essence` |
| Red Pepper Essence | essence | essence | 5.7 ± 0.1 % | 38,552 | `red_pepper_essence` |
| Wanted Poster Essence | essence | essence | 4.6 ± 0.1 % | 38,703 | `wanted_poster_essence` |
| Sunglasses Essence | essence | essence | 4.2 ± 0.1 % | 38,205 | `sunglasses_essence` |
| Cursed Katana Essence | essence | essence | 3.3 ± 0.1 % | 38,835 | `cursed_katana_essence` |
| Guillotine Essence | essence | essence | 3.1 ± 0.1 % | 38,646 | `guillotine_essence` |
| Black Cat Essence | essence | essence | 1.6 ± 0.1 % | 38,457 | `black_cat_essence` |
| Ninja and Mouse Essence | essence | essence | 1.0 ± 0.1 % | 39,107 | `ninja_and_mouse_essence` |
| Flush Essence | essence | essence | 0.9 ± 0.0 % | 38,708 | `flush_essence` |
| Void Party Essence | essence | essence | 0.7 ± 0.0 % | 38,524 | `void_party_essence` |
