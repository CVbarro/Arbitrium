from ui import UI
from core import CommandRegistry, Shell, Executor

class CLI:
    def __init__(self, wrapper: Shell, executor: Executor) -> None:
        self.wrapper = wrapper
        self.executor = executor

    def _help(self) -> None:
        UI.help(CommandRegistry.COMMANDS)

    def menu(self) -> None:
        UI.info("Modo interativo. Digite 'ajuda' para ver os comandos.")

        while True:
            entry = UI.prompt()
            if not entry:
                continue

            match entry.lower():

                case "ajuda" | "help":
                    self._help()

                case "sair" | "exit" | "quit":
                    UI.exit()
                    break

                case _:
                    try:
                        parsed = self.wrapper.translate(entry)

                        result = self.executor.execute(parsed)

                        if result.stdout:
                            UI.output(result.stdout)

                        if result.stderr:
                            UI.error(result.stderr)

                    except Exception as e:
                        UI.error(str(e))