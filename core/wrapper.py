from abc import ABC, abstractmethod

from .commands import ParsedPipeline


class Wrapper(ABC):
    
    @abstractmethod
    def translate(self, raw_input: str) -> ParsedPipeline:
        """Traduz um comando em texto para um ParsedPipeline."""
        ...