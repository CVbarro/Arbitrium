from __future__ import annotations

from prompt_toolkit import PromptSession as PTPromptSession

from core.history import HistoryManager

from .prompt_completer import PromptCompleter


class PromptSession:

    def __init__(
        self,
        completer: PromptCompleter,
        history: HistoryManager,
    ) -> None:

        self._history = history

        self._session = PTPromptSession(
            completer=completer,
            history=history.prompt_history,
            complete_while_typing=False,
            
        )

    def prompt(self) -> str:

        return self._session.prompt(
            [
                (
                    "#B08D57 bold",
                    "ARBITRIUM",
                ),
                (
                    "ansibrightblack",
                    " > ",
                ),
            ]
        )