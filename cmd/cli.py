import typer
import shlex
from ui import UI

class CLI:
    def __init__(self) -> None:
        pass

    def menu(self) -> None:
        typer.secho("Modo interativo. Digite 'ajuda' para ver os comandos.", fg=typer.colors.CYAN)

        while True:
            entry = UI.prompt()
            if not entry:
                continue

            partes = shlex.split(entry)
            prompt_command, args = partes[0].lower(), partes[1:]

            match prompt_command:
                
                case "sair" | "exit" | "quit":
                    UI.exitArb()
                    break