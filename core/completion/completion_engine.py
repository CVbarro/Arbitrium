from __future__ import annotations

from core.session import Context

from .command_provider import CommandProvider
from .history_provider import HistoryProvider
from .path_provider import PathProvider
from .variable_provider import VariableProvider


class CompletionEngine:

    def __init__(
        self,
        command_provider: CommandProvider,
        path_provider: PathProvider,
        variable_provider: VariableProvider,
        history_provider: HistoryProvider,
    ) -> None:

        self.command_provider = command_provider
        self.path_provider = path_provider
        self.variable_provider = variable_provider
        self.history_provider = history_provider

    def complete(
        self,
        text: str,
        context: Context,
    ) -> list[str]:

        text = text.rstrip()

        if not text:
            return self.command_provider.complete("")

        # Ainda digitando o comando
        if " " not in text:

            suggestions: list[str] = []

            suggestions.extend(
                self.history_provider.complete(
                    text,
                    context,
                )
            )

            suggestions.extend(
                self.command_provider.complete(
                    text,
                )
            )

            return self._unique(suggestions)

        # Último argumento digitado
        argument = text.rsplit(" ", 1)[-1]

        # Variáveis de ambiente
        if argument.startswith("%"):
            return self.variable_provider.complete(
                argument,
                context,
            )

        # Caminhos (arquivos/diretórios)
        return self.path_provider.complete(
            argument,
            context,
        )

    @staticmethod
    def _unique(
        values: list[str],
    ) -> list[str]:

        seen: set[str] = set()

        result: list[str] = []

        for value in values:

            if value in seen:
                continue

            seen.add(value)
            result.append(value)

        return result