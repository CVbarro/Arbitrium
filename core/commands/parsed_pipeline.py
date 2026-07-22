from dataclasses import dataclass

from .parsed_command import ParsedCommand
from .redirect import Redirect


@dataclass(frozen=True)
class ParsedPipeline:

    commands: list[ParsedCommand]
    redirect: Redirect | None = None


    def __len__(self) -> int:
        return len(self.commands)

    