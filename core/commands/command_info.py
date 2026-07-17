from collections.abc import Callable
from dataclasses import dataclass


@dataclass(frozen=True)
class CommandInfo:
    powershell: str
    description: str
    category: str

    validator: Callable[[list[str]], None] | None = None