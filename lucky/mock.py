"""A made-up toy game behind the simulator interface, so that the training loop and the rules can run without the real game.

Its rules are invented (the pay of a symbol is a formula of its index) and have nothing to do with the real game. Policies trained on it are
useless elsewhere.
"""
import random

from .spec import ITEMS, SYMBOLS
from .types import Action, Item, Observation

RENTS = [25, 45, 75, 110]
DEVICES = ["swapping_device", "oil_can", "oil_can_essence", "credit_card_essence", "shattered_mirror_essence"]  # their effects here are invented too


def pay(name):
    return SYMBOLS.index(name) % 4


class MockGame:
    def reset(self, floor, seed):
        r = random.Random(seed)
        self.floor, self.deck, self.items, self.coins = floor, [r.choice(SYMBOLS) for _ in range(4)], [], 5
        self.paid, self.left, self.spins, self.end = 0, 4, 0, "running"
        self.removals, self.prompt, self.options, self.board, self.sel, self.hold = 1, "", [], [None] * 20, [], 0

    def clone(self):
        c = MockGame.__new__(MockGame)
        c.__dict__.update({k: (list(v) if isinstance(v, list) else v) for k, v in self.__dict__.items()})
        c.items = [Item(i.name, i.count, i.saved_value, i.disabled) for i in self.items]
        return c

    def outcome(self):
        return self.end

    def can_remove(self, symbol):
        return symbol in self.deck

    def can_use(self, item):
        return True

    def _has(self, name):
        return any(i.name == name and not i.disabled for i in self.items)

    def observe(self):
        return Observation(
            floor=self.floor, coins=self.coins, rent_due=RENTS[min(self.paid, 3)], spins_left=self.left, rents_paid=self.paid, rents_total=len(RENTS),
            spins=self.spins, reroll_tokens=0, removal_tokens=self.removals, prompt=self.prompt, options=list(self.options),
            symbols={n: self.deck.count(n) for n in dict.fromkeys(self.deck)}, items=[Item(i.name, i.count, i.saved_value, i.disabled) for i in self.items],
            board=[self.board[r * 5:r * 5 + 5] for r in range(4)], swap_selected=list(self.sel), swap_left=2 - len(self.sel) if self.prompt == "swap_prompt_1" else 0)

    def legal_actions(self):
        if self.end != "running":
            return []
        if self.prompt == "removal_token_prompt":
            return [Action("choose", "<icon_deny>")] + [Action("remove", n) for n in dict.fromkeys(self.deck)]
        if self.prompt:
            out = [Action("choose", n) for n in self.options]
            if self.prompt == "swap_prompt_1":
                out += [Action("select_cell", index=i) for i in range(20) if self.board[i] and i not in self.sel]
            if self.prompt == "oil_can_prompt":
                out += [Action("select_reel", index=i) for i in range(5)]
            return out
        return [Action("spin")] + ([Action("open_removal")] if self.removals and len(self.deck) > 1 else []) + [Action("toggle_item", i.name) for i in self.items]

    def step(self, a, seed):
        r = random.Random(seed)
        if a.kind == "toggle_item":
            i = next(i for i in self.items if i.name == a.name)
            i.disabled = not i.disabled
        elif a.kind == "open_removal":
            self.prompt, self.options = "removal_token_prompt", ["<icon_deny>"]
        elif a.kind == "remove":
            self.deck.remove(a.name)
            self.removals, self.prompt, self.options = self.removals - 1, "", []
        elif a.kind == "spin":
            cells = [None] * 20
            for n, i in zip(self.deck, r.sample(range(20), min(20, len(self.deck)))):
                cells[i] = n
            self.board, self.left, self.spins, self.hold = cells, self.left - 1, self.spins + 1, 0
            self._ask(r)
        elif self.prompt == "swap_prompt_1" and a.kind == "select_cell":
            self.sel.append(a.index)
            if len(self.sel) == 2:
                i, j = self.sel
                self.board[i], self.board[j], self.sel = self.board[j], self.board[i], []
                self._ask(r, 1)
        elif self.prompt == "swap_prompt_1":
            self.sel = []
            self._ask(r, 1)
        elif self.prompt == "oil_can_prompt":
            self.hold = 1 + a.index if a.kind == "select_reel" else 0
            self._pay(r)
        elif self.prompt == "rent_due":
            self._pay_rent()
        elif self.prompt == "removal_token_prompt" or a.name == "skip":
            self.prompt, self.options = "", []
        elif a.name == "reroll_pay":
            self.coins -= 1
            self._offer(r)
        elif self.prompt == "add_tile":
            self.deck.append(a.name)
            self.coins += 3 * self._has("shattered_mirror_essence")
            self.prompt, self.options = "", []
        elif self.prompt == "add_item":
            self.items.append(Item(a.name))
            self._offer(r)

    def _ask(self, r, stage=0):
        """prompts between the spin and its payout"""
        if stage == 0 and self._has("swapping_device"):
            self.prompt, self.options = "swap_prompt_1", ["<icon_deny>"]
        elif self._has("oil_can_essence") or self._has("oil_can"):
            self.prompt, self.options = "oil_can_prompt", ["<icon_deny>"]
        else:
            self._pay(r)

    def _pay(self, r):
        """a symbol pays more in the middle column and in the held reel; rent is due every 4 spins"""
        for i, n in enumerate(self.board):
            if n:
                self.coins += pay(n) * (2 if i % 5 == 2 else 1) + (1 if i % 5 == self.hold - 1 else 0)
        self.coins -= 2 * self._has("shattered_mirror_essence")
        if self.left:
            self._offer(r)
        elif self.coins < RENTS[self.paid]:
            self.end, self.prompt, self.options = "loss", "", []
        else:
            self.prompt, self.options = "rent_due", ["pay_reply"]

    def _pay_rent(self):
        self.coins -= RENTS[self.paid]
        self.paid, self.left = self.paid + 1, 4
        if self.paid == len(RENTS):
            self.end, self.prompt, self.options = "win", "", []
        else:
            have = {i.name for i in self.items}
            self.prompt, self.options = "add_item", [n for n in DEVICES if n not in have] + ["skip"]

    def _offer(self, r):
        n = 20 if self._has("credit_card_essence") else 3
        self.prompt, self.options = "add_tile", r.sample(SYMBOLS, n) + ["skip"] + (["reroll_pay"] if self.coins > 0 else [])


assert all(d in ITEMS for d in DEVICES)
