from core import (
    ArbitriumError,
    CommandRegistry,
    Context,
    Session,
    TranslationError,
)
from core.executor import Executor
from core.shell import Shell
from ui import UI


class CLI:

    def __init__(
        self,
        shell: Shell,
        executor: Executor,
        context: Context,
        session: Session,
    ) -> None:

        self.context = context
        self.session = session

        self.session.restore_into(self.context)

        self.shell = shell
        self.executor = executor

    def _help(self) -> None:
        UI.help(CommandRegistry.all())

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
                    self.session.save(self.context)
                    UI.exit()
                    break

                case _:

                    try:

                        self.context.record(entry)

                        parsed = self.shell.translate(entry)

                        result = self.executor.execute(
                            parsed,
                            self.context,
                        )

                        self.context.last_exit_code = (
                            result.returncode
                        )

                        self.session.save(self.context)

                        if result.stdout:
                            UI.output(result.stdout)

                        if result.stderr:
                            UI.error(result.stderr)

                    except TranslationError:

                        command = entry.split(
                            maxsplit=1
                        )[0]

                        UI.command_not_found(
                            command,
                            CommandRegistry.all(),
                        )

                    except SystemExit:
                        self.session.save(self.context)
                        UI.exit()
                        break

                    except ArbitriumError as error:
                        UI.error(str(error))

                    except Exception as error:
                        UI.error(
                            f"Erro interno: {error}"
                        )