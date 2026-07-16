from dataclasses import dataclass

@dataclass(frozen=True)
class CommandInfo():
    powershell: str
    description: str
    category: str