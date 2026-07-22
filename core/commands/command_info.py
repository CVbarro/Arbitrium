from collections.abc import Callable
from dataclasses import dataclass
from typing import Literal

BuiltinName = Literal[
    "cd",
    "pwd",
    "history",
    "export",
    "unset",
    "alias",
    "clear",
    "exit",
]


@dataclass(frozen=True, slots=True)
class CommandInfo:
    name: str
    powershell: str
    description: str
    category: str

    validator: Callable[[list[str]], None] | None = None
    builtin: BuiltinName | None = None