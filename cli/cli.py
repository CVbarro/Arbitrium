from core import (
    ArbitriumError,
    CommandRegistry,
    Context,
    Executor,
    Session,
    Shell,
    TranslationError,
)
from ui import UI


class CLI:

    def __init__(
        self,
        wrapper: Shell,
        executor: Executor,
        context: Context,
        session: Session,
    ) -> None:
        self.context = context
        self.session = session

        self.session.restore_into(self.context)

        self.wrapper = wrapper
        self.executor = executor

    def _help(self) -> None:
        UI.help(CommandRegistry.COMMANDS)

    def menu(self) -> None:

        UI.info(
            "Modo interativo. Digite 'ajuda' para ver os comandos."
        )

        while True:

            entry = UI.prompt().strip()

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

                        self.context.record(entry)

                        parsed = self.wrapper.translate(entry)

                        result = self.executor.execute(
                            parsed,
                            self.context,
                        )

                        self.context.last_exit_code = result.returncode

                        self.session.save(self.context)

                        if result.stdout:
                            UI.output(result.stdout)

                        if result.stderr:
                            UI.error(result.stderr)

                    except TranslationError:

                        command = entry.split(maxsplit=1)[0]

                        UI.command_not_found(
                            command,
                            CommandRegistry.COMMANDS,
                        )

                    except ArbitriumError as error:
                        UI.error(str(error))

                    except Exception as error:
                        UI.error(f"Erro interno: {error}")