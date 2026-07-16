from dataclasses import dataclass
from .command_info import CommandInfo



@dataclass(frozen=True)

class ParsedCommand:

    command: CommandInfo
    args: list[str]
    raw: str = ""