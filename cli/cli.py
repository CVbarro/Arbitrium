from prompt_toolkit.patch_stdout import patch_stdout

from core import (
    ArbitriumError,
    CommandRegistry,
    Context,
    Session,
    TranslationError,
)
from core.completion import (
    CommandProvider,
    CompletionEngine,
    HistoryProvider,
    PathProvider,
    VariableProvider,
)
from core.executor import Executor
from core.history import HistoryManager
from core.shell import Shell
from ui import (
    UI,
    PromptCompleter,
    PromptSession,
)


class CLI:

    def __init__(
        self,
        shell: Shell,
        executor: Executor,
        context: Context,
        session: Session,
        history: HistoryManager,
    ) -> None:

        self.context = context
        self.session = session
        self.history = history

        self.shell = shell
        self.executor = executor

        # =====================================================
        # Autocomplete
        # =====================================================

        command_provider = CommandProvider()
        path_provider = PathProvider()
        variable_provider = VariableProvider()
        history_provider = HistoryProvider()

        engine = CompletionEngine(
            command_provider=command_provider,
            path_provider=path_provider,
            variable_provider=variable_provider,
            history_provider=history_provider,
        )

        completer = PromptCompleter(
            engine=engine,
            context=self.context,
        )

        prompt = PromptSession(
            completer=completer,
            history=self.history,
        )

        UI.configure_prompt(prompt)

    def _help(self) -> None:
        UI.help(CommandRegistry.all())

    def menu(self) -> None:

        UI.info(
            "Modo interativo. Digite 'ajuda' para ver os comandos."
        )

        while True:

            try:

                with patch_stdout():
                    entry = UI.prompt().strip()

            except (EOFError, KeyboardInterrupt):

                self.session.save(self.context)
                UI.exit()
                break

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

                        parsed = self.shell.translate(
                            entry,
                        )

                        result = self.executor.execute(
                            parsed,
                            self.context,
                        )

                        self.history.record(
                            entry,
                        )

                        self.context.last_exit_code = (
                            result.returncode
                        )

                        self.session.save(
                            self.context,
                        )

                        if result.stdout:
                            UI.output(result.stdout)

                        if result.stderr:
                            UI.error(result.stderr)

                    except TranslationError:

                        command = entry.split(
                            maxsplit=1,
                        )[0]

                        UI.command_not_found(
                            command,
                            CommandRegistry.all(),
                        )

                    except SystemExit:

                        self.session.save(
                            self.context,
                        )

                        UI.exit()
                        break

                    except ArbitriumError as error:

                        UI.error(
                            str(error),
                        )

                    except Exception as error:

                        UI.error(
                            f"Erro interno: {error}"
                        )