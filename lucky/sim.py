"""The simulator interface. This project does not contain a simulator: write your own class with these methods.
docs/interface.md describes every method, field and prompt type in full.

`clone()` is independent and cheap, all chance in a step comes from its `seed`, and `observe()` shows only what a player can see. Ideally a
simulator matches the original game at every decision, random numbers included.

A running game that cannot be copied may leave out `clone()` and offer `removal_entries()` instead: the list of the symbols in its removal panel, one
entry per line of the panel. Then only tier `live` can play (docs/original-game.md).
"""
from typing import List, Protocol, runtime_checkable

from .types import Action, Observation


@runtime_checkable
class Simulator(Protocol):
    def reset(self, floor: int, seed: int) -> None:
        """start a new game"""

    def observe(self) -> Observation:
        """the visible state at the current decision"""

    def legal_actions(self) -> List[Action]:
        """every action possible now, in a fixed order; empty when the game is over

        Exactly what the game lets a player do; one choice too many makes every win rate wrong. See "Forced choices" in docs/interface.md.
        """

    def step(self, action: Action, seed: int) -> None:
        """apply the action and run on to the next decision (a spin includes its payout and rent, up to the next prompt or the main screen)

        Also accepts "toggle_item" while an offer or a rent prompt is open, although `legal_actions` does not list it there (docs/interface.md).
        """

    def clone(self) -> "Simulator":
        """an independent copy of the full state"""

    def outcome(self) -> str:
        """"running", "win" or "loss" """

    def can_remove(self, symbol: str) -> bool:
        """whether removing this owned symbol would really remove it now (an active fine print can protect a symbol)"""

    def can_use(self, item: str) -> bool:
        """whether clicking this item would have an effect now (some items do nothing until they are charged)"""
