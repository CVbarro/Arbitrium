from abc import ABC, abstractmethod
from .commands import ParsedCommand


class Wrapper(ABC):
    
    @abstractmethod
    def translate(self, raw_input: str) -> ParsedCommand:
        """Deve levantar TranslationError se a sintaxe for inválida."""
        raise NotImplementedError