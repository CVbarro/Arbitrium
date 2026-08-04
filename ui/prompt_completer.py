from __future__ import annotations

from prompt_toolkit.completion import Completer, Completion
from prompt_toolkit.document import Document

from core.completion import CompletionEngine
from core.session import Context


class PromptCompleter(Completer):

    def __init__(
        self,
        engine: CompletionEngine,
        context: Context,
    ) -> None:

        self.engine = engine
        self.context = context

    def get_completions(
        self,
        document: Document,
        complete_event,
    ):

        if (
            not complete_event.completion_requested
            and not document.text_before_cursor
        ):
            return

        text = document.text_before_cursor

        suggestions = self.engine.complete(
            text=text,
            context=self.context,
        )

        current_token = document.get_word_before_cursor()

        for suggestion in suggestions:

            yield Completion(
                suggestion,
                start_position=-len(current_token),
            )