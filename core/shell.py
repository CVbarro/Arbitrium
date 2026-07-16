from .commands import ParsedCommand, CommandRegistry
import shlex

class Shell():
    

    def translate(self, raw_input: str) -> ParsedCommand:
        tokens = shlex.split(raw_input.strip())

        if not tokens:
            raise ValueError("Nenhum comando informado.")
        
        cmdlet, *args = tokens
        info = CommandRegistry.get(cmdlet.lower())

        if info is None:
            raise ValueError(f"Comando '{cmdlet}' não encontrado.")

        return ParsedCommand(
            command= info,
            args=args,
            raw=raw_input,
        )