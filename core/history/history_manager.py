from __future__ import annotations

from prompt_toolkit.history import InMemoryHistory

from core.session import Context


class HistoryManager:

    def __init__(
        self,
        context: Context,
    ) -> None:

        self._context = context
        self.prompt_history = InMemoryHistory()

        # Sincroniza o histórico persistido no Context
        # com o histórico utilizado pelo prompt_toolkit.
        for command in context.history:

            command = command.strip()

            if command:
                self.prompt_history.append_string(
                    command,
                )

    def record(
        self,
        command: str,
    ) -> None:

        command = command.strip()

        if not command:
            return

        self._context.record(command)

        self.prompt_history.append_string(
            command,
        )