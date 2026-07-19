from dataclasses import dataclass

from .parsed_command import ParsedCommand


@dataclass(frozen=True)
class ParsedPipeline:

    commands: list[ParsedCommand]

    def __len__(self):
        return len(self.commands)

    