from __future__ import annotations

from core.parsing import Token, TokenType

from .alias_registry import AliasRegistry


class AliasResolver:
    """
    Resolve aliases sobre os tokens produzidos pelo Lexer.

    Apenas o primeiro token WORD da entrada pode ser um alias.
    """

    @classmethod
    def resolve(
        cls,
        tokens: list[Token],
    ) -> list[Token]:

        if not tokens:
            return tokens

        first = tokens[0]

        if first.type is not TokenType.WORD:
            return tokens

        command = AliasRegistry.get(
            first.value,
        )

        if command is None:
            return tokens

        resolved = Token(
            type=TokenType.WORD,
            value=command,
        )

        return [
            resolved,
            *tokens[1:],
        ]