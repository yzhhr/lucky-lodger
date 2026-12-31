"""What a simulator must report, and the actions it must accept. Plain data; no game logic. Every field is explained in docs/interface.md."""
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Sequence, Tuple


@dataclass(frozen=True)
class Action:
    """kind: spin | open_removal | choose | remove | toggle_item | use_item | select_cell | select_reel
    choose: answer to the open prompt; `name` = offered symbol / item, or a button label ("skip", "reroll_pay", "<icon_deny>", ...)
    remove / toggle_item / use_item: `name` = symbol / item. select_cell: index = row * 5 + column. select_reel: index = 0..4"""
    kind: str
    name: str = ""
    index: int = -1


@dataclass
class Item:
    name: str
    count: float = 1.0        # 1 for an ordinary item; more if it stands for several copies or shows a charge
    saved_value: float = 0.0  # the item's stored progress / value
    disabled: bool = False    # switched off by the player


@dataclass
class SymbolInstance:
    """one owned symbol; only values that differ from the defaults matter"""
    name: str
    permanent_bonus: float = 0.0
    permanent_multiplier: float = 1.0
    saved_value: float = 0.0
    times_displayed: float = 0.0  # appearances on the board so far; used only for the symbols in spec.COUNTED


@dataclass
class Observation:
    floor: int
    coins: float
    rent_due: float
    spins_left: int
    rents_paid: int
    rents_total: int
    spins: int                       # spins played so far
    reroll_tokens: float = 0
    removal_tokens: float = 0
    essence_tokens: float = 0
    boss_fight: bool = False
    boss_hp: float = 1                                       # only the ratio is used. Full before the fight, not 0
    boss_max_hp: float = 1
    fine_print: List[int] = field(default_factory=list)      # numbers of the active fine prints
    prompt: str = ""                                         # type of the open prompt, "" on the main screen
    options: List[str] = field(default_factory=list)         # what the open prompt offers, in order
    symbols: Dict[str, int] = field(default_factory=dict)    # owned symbols by type
    items: List[Item] = field(default_factory=list)
    board: Sequence[Sequence[Optional[str]]] = ()            # 4 rows of 5, the board shown now; None or "empty" = empty cell
    swap_selected: List[int] = field(default_factory=list)   # cells already selected in a swap prompt
    swap_left: int = 0                                       # cells still to select
    destroyed_items: List[str] = field(default_factory=list)    # one entry per destroyed item
    destroyed_symbols: List[str] = field(default_factory=list)  # one entry per destroyed symbol; removed ones do not count
    instances: List[SymbolInstance] = field(default_factory=list)
    fine_print_targets: List[str] = field(default_factory=list)  # symbol / item named by an active fine print, one entry per fine print

