from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass

from .builtin_name import BuiltinName
from .command_target import CommandTarget


@dataclass(frozen=True, slots=True)
class CommandInfo:

    name: str
    description: str
    category: str

    command: CommandTarget | None = None

    validator: Callable[[list[str]], None] | None = None

    builtin: BuiltinName | None = None