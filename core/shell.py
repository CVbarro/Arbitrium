import shlex

from .commands import CommandRegistry, ParsedCommand
from .utils import TranslationError
from .wrapper import Wrapper


class Shell(Wrapper):
    

    def translate(self, raw_input: str) -> ParsedCommand:
        try:
            tokens = shlex.split(raw_input.strip())
        except ValueError as e:
            raise TranslationError(str(e)) from e

        if not tokens:
            raise TranslationError(
                "Nenhum comando informado."
    )
        
        cmdlet, *args = tokens
        command = CommandRegistry.get(cmdlet.lower())

        if command is None:
            raise TranslationError(
                f"Comando '{cmdlet}' não encontrado."
    )   
        
        if command.validator:
            command.validator(args)

        return ParsedCommand(
            info=command,
            args=args,
            raw=raw_input,
        )