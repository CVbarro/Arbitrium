from __future__ import annotations

from prompt_toolkit import PromptSession as PTPromptSession
from prompt_toolkit.history import InMemoryHistory

from .prompt_completer import PromptCompleter


class PromptSession:

    def __init__(
        self,
        completer: PromptCompleter,
    ) -> None:

        self._session = PTPromptSession(
        completer=completer,
        history=InMemoryHistory(),
        complete_while_typing=False,
    )

    def prompt(self) -> str:

        return self._session.prompt(
            [
                ("#B08D57 bold", "ARBITRIUM"),
                ("ansibrightblack", " > "),
            ]
        )