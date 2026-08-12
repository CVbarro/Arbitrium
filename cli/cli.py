from prompt_toolkit.patch_stdout import patch_stdout

from core import (
    ArbitriumError,
    Context,
    Session,
    TranslationError,
)
from core.commands import CommandRegistry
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

    # =========================================================
    # HELP
    # =========================================================

    def _help(
        self,
        args: list[str],
    ) -> None:

        if not args:

            UI.help()
            return

        action = args[0].lower()

        # -----------------------------------------------------
        # ajuda <comando>
        # -----------------------------------------------------

        if action not in {
            "busca",
            "search",
            "categoria",
            "category",
            "categorias",
            "categories",
        }:

            UI.help(action)
            return

        # -----------------------------------------------------
        # ajuda busca <termo>
        # -----------------------------------------------------

        if action in {
            "busca",
            "search",
        }:

            if len(args) < 2:

                UI.warning(
                    "Uso: ajuda busca <termo>"
                )

                return

            query = " ".join(args[1:])

            UI.help_search(query)

            return

        # -----------------------------------------------------
        # ajuda categoria <nome>
        # -----------------------------------------------------

        if action in {
            "categoria",
            "category",
        }:

            if len(args) < 2:

                UI.warning(
                    "Uso: ajuda categoria <nome>"
                )

                return

            category = " ".join(args[1:])

            UI.help_category(category)

            return

        # -----------------------------------------------------
        # ajuda categorias
        # -----------------------------------------------------

        if action in {
            "categorias",
            "categories",
        }:

            UI.help_categories()

    # =========================================================
    # MENU
    # =========================================================

    def menu(self) -> None:

        UI.info(
            "Modo interativo. "
            "Digite 'ajuda' para ver os comandos."
        )

        while True:

            try:

                with patch_stdout():

                    entry = UI.prompt().strip()

            except (EOFError, KeyboardInterrupt):

                self.session.save(
                    self.context,
                )

                UI.exit()
                break

            if not entry:
                continue

            # =================================================
            # HELP
            # =================================================

            parts = entry.split()

            if parts[0].lower() in {
                "ajuda",
                "help",
            }:

                try:

                    self._help(
                        parts[1:],
                    )

                except ArbitriumError as error:

                    UI.error(
                        str(error),
                    )

                continue

            # =================================================
            # EXIT
            # =================================================

            if parts[0].lower() in {
                "sair",
                "exit",
                "quit",
            }:

                self.session.save(
                    self.context,
                )

                UI.exit()
                break

            # =================================================
            # COMMAND EXECUTION
            # =================================================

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

                    UI.output(
                        result.stdout,
                    )

                if result.stderr:

                    UI.error(
                        result.stderr,
                    )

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
                    f"Erro interno: {error}",
                )