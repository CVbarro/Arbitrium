from __future__ import annotations

from .alias import AliasResolver
from .commands import ParsedPipeline
from .parsing import Lexer, Parser
from .utils import TranslationError
from .wrapper import Wrapper


class Shell(Wrapper):

    def __init__(
        self,
        lexer: Lexer | None = None,
        parser: Parser | None = None,
    ) -> None:

        self._lexer = lexer or Lexer()
        self._parser = parser or Parser()

    # ==========================================================
    # TRANSLATE
    # ==========================================================

    def translate(
        self,
        raw_input: str,
    ) -> ParsedPipeline:

        raw_input = raw_input.strip()

        if not raw_input:

            raise TranslationError(
                "Nenhum comando informado."
            )

        # ======================================================
        # ALIAS
        # ======================================================

        resolved = AliasResolver.resolve(
            raw_input,
        )

        # ======================================================
        # LEXER
        # ======================================================

        tokens = self._lexer.tokenize(
            resolved,
        )

        # ======================================================
        # PARSER
        # ======================================================

        return self._parser.parse(
            tokens,
        )