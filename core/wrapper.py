from abc import ABC, abstractmethod

from .commands import ParsedCommand


class Wrapper(ABC):
    
    @abstractmethod
    def translate(self, raw_input: str) -> ParsedCommand:
        """Traduz texto bruto em um ParsedCommand."""
        ...