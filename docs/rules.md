# Writing the rules against the interface

A few prompts are bad for a policy and good for looking ahead. `lucky/rules.py` has all of them; this page explains the ideas. The tiers in `lucky/player.py` differ in how they decide:

| | tier `low` | tier `default` |
|---|---|---|
| removals | removal macro | same |
| swap devices | best pair by coins | candidates scored with the network |
| oil can, with the essence | best reel by coins | the same, then checked with the network |
| oil can, plain item | the policy decides | checked with the network |
| credit card essence | always reroll a narrow offer | reroll unless the network clearly prefers the narrow offer |
| shattered mirror essence | left alone | switched on only for the pick |
| time per game, relative | 1 | about 5 |

Tier `live` is for a game that cannot be copied: only the removal macro, the switches of the credit card and mirror essences, and always a reroll of a narrow offer. The network answers the swap and oil can prompts. See [original-game.md](original-game.md).

`s400` and `s1600` are `default` plus the tree search at the end of this page. **`default` itself does no tree search**: at these few prompts it tries each option up to the next decision and
scores what it finds. All other choices are the network's own.

On the same 225,000 games, with the same network, `default` won 0.18 ± 0.02 points more than `low`. It was tested as a whole, so this gain cannot be split over the single rules.
The checkpoint was trained with the rules of `low`. What the released network loses without each rule is in [experiments.md](experiments.md#what-each-rule-is-worth-now); earlier networks lost about 0.7 points when only the swap rule was switched off.

    from lucky.player import Player
    player = Player(net, "default")
    env = player.env(sim)
    env.reset(20, seed)
    while not env.done():
        action, prob, win = player.pick(env)
        env.step(action)

Every rule scored with the network has its own switch in `rules.RuleConfig` (`swap_value_essence`, `swap_value_plain`, `oil_value_essence`, `oil_value_plain`, `card_value`).
All of this needs a faithful simulator with a cheap `clone()`: `default` makes up to about 1,800 simulator steps for one swap prompt.

## Look ahead without cheating

Clone the state, step the clone with seeds of your own, look at the result. Never use the seed of the real step: this would be looking into the future.
Try all options on the same private seeds. The luck is then the same for every option, and few seeds are enough.

## Scoring with the network

Coins now are not always what wins. `default` plays an option to the next decision and scores the state it reaches:

    score = reward on the way + network value of the state       (a finished game counts its real result)

Inside such a trial the rules of `low` act, otherwise looking ahead would never end.
The best of many noisy scores looks better than it is, so every choice has two rounds:

    round 1: all options on 8 private seeds, take the best
    round 2: it must beat the usual answer on 32 other seeds

For the oil can and the credit card the gain must be larger than one standard error of the paired difference. If not, the usual answer stays.

This fails where the effect comes later than the next decision. For item clicks it cost 0.35 points compared with the network's own choice, so the rules do not use it there.

## 1. Removal macro (all tiers)

The game needs three clicks to remove a symbol: open the panel, choose, close. For a policy this is three decisions with a delayed result.

    on the main screen, if the panel can be opened:
        replace "open panel" by "remove X" for every owned X that would really go away
    playing "remove X" = open, remove X, close the panel

Some fine prints protect symbols. Ask the simulator (`can_remove`), otherwise the policy clicks in vain.

## 2. Swap devices

Both devices let you exchange two cells after the spin and before the payout. First scan all pairs by coins:

    base = coins after "deny"
    for each of the 190 pairs (only cells that show a symbol):
        gain = mean over 2 private seeds of (coins after the swap - base)

**`low`:** swap the best pair if its gain reaches the threshold, else deny. Threshold: 1 coin for the plain device, which works on every spin; 30 coins for the essence, which has few uses.

**`default`:** no threshold. A swap can also create or destroy symbols, and coins do not show what that is worth.

    shortlist (24 at most): deny, the 8 best pairs by coins, and one pair for every other deck a swap can lead to
    score them with the network on 8 seeds
    score the best 3 and deny on 32 other seeds; swap if the best one beats deny

Cost in `default`: up to about 1,800 simulator steps and 320 network evaluations per prompt (210 on average). The plain device asks on every spin,
so move the coin scan into your simulator's language if it is slow.

## 3. Credit card essence

The rules call a symbol offer wide if it has 20 or more legal actions.

It widens offers but costs coins on spins. Switching is free, so own both sides:

    before a spin: switch it off (not in the boss fight)
    in the rent prompt and on the main screen: switch it on
    in a narrow offer: switch it on and pay for one reroll, so that the wide offer appears

**`default`:** the last line is checked. Compare "card on + one paid reroll" with "keep the narrow offer", each after the policy's own pick from that offer. Keep the narrow offer only if it is
better by more than one standard error. Cost: 16 trials, or 80 if the second round is needed.

Switching while a normal offer is open works through the inventory, so the simulator must accept it there too. In a wide offer the game hides the inventory button, so nothing can be switched there.
The card does nothing before the first spin after you got it; until then do not click items that open offers.
If a fine print blocks switches, stop clicking.

### The plain credit card (not in the rules)

The plain card can do something similar, but the rules here handle only the essence. The card counts the spins played while it is on, and it widens offers only while its counter is 0.
A card that is switched off does not count. So it can be held at 0 and used again and again:

    1. get the counter to 0 and switch the card off: right after you take it (counter still 0), or right after the spin whose offer it made wide
    2. spin with the card off
    3. on the main screen: switch it on, click the item that opens offers (bomb, booster pack, lunchbox, adoption papers), choose from 20 cards; every further click is wide too
    4. switch it off before the next spin

For the offer after a rent: spin with the card off, switch it on in the rent prompt, pay, choose from 20 cards, switch it off on the main screen. A newly taken card must first have been owned
during a spin.

This was confirmed in single test cases, not in full games. **Its effect on the win rate was never measured.** We only have an upper limit for the offers after a rent: the chance existed in
894 of 75,000 games, and 20 of those were lost, so it cannot be worth more than about 0.03 points there. For the clicked offers no limit was computed; a card and such an item were owned together in 0.9 % of games.

## 4. Oil can

    for each of the 5 reels and for "deny": mean coins over 8 private seeds
    take the best reel if it is not worse than "deny"

This answers the prompt of the oil can essence. **`default`:** the answer is then compared with the other reels and "deny" by network score, in two rounds as above.
The prompt of the plain oil can works the same way, with the policy's own choice as the usual answer. Cost: 48 trials, or 112 with the second round.

## 5. Shattered mirror essence (from `default` upwards)

Off for the spin and while looking at the offer, on for the pick itself. No look-ahead. In a wide offer the original does not allow this switch, so there the mirror simply stays off. Our simulator did allow it ([what this means for the win rate](winrate.md#how-the-win-rate-is-counted)). Scoring this switch with the network made play worse.

## Tree search (`s400`, `s1600`)

`lucky/search.py`. The search runs only if the network is unsure: win probability between 0.30 and 0.95, and no action with a probability of 0.98 or more. That is about three decisions per game.

Roughly how long one searched decision takes on a few CPU cores:

| | `s400` | `s1600` |
|---|---|---|
| our compiled evaluator, simulator included (not public) | about 0.3 s | 1 to 2 s, sometimes several |
| the Python code here, network and tree only | 1 to 2 s | 3 to 10 s |
| on top: your simulator | about 3,000 steps and as many clones | about 12,000 |

Times depend on the CPU. Large decks take longer, and a swap prompt inside the tree can multiply the simulator steps. A simulator that needs 1 ms for a step with its clone thus adds
3 s to `s400`. `default` is the recommended tier: any gain of the search over it was too small to show in 30,000 counted games.

- 8 independent trees, 400 or 1,600 steps each. The visits of all trees are added, and the most visited action is played.
- Inside a tree: PUCT (constant 1.25). The network gives the prior and the values; there are no playouts to the end of the game.
- Outcomes are random, so an action has several possible next states. A new one is drawn while fewer than sqrt(visits + 1) were drawn; otherwise an old one is used again.
- On its first visit an action is scored by the network's own estimate for it, without a simulator step.
- The rules of `low` and the mirror rule act inside the tree. A swap prompt there counts as 30 steps and an oil can prompt as 6, because they are slow.
- It never switches to an action the policy gives less than 1 %, nor to a paid reroll. If all trees together made fewer than 800 steps, the policy's choice stays.

Each tree draws its chance from a private stream. It averages over what could happen and never sees what will happen.

The changes are rare: about one choice in nine games (`s400`) or one in six (`s1600`). On 30,000 games a gain over `default` was too small to show; a small one is likely ([results](winrate.md#results)).

## Forced choices

Some prompts leave less choice than usual, for example a symbol offer without "skip". The list is in [interface.md](interface.md#forced-choices).
