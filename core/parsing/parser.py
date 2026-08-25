from __future__ import annotations

from core.commands import (
    CommandRegistry,
    ParsedCommand,
    ParsedPipeline,
    Redirect,
)
from core.utils import TranslationError

from .lexer import Token, TokenType


class Parser:
    """
    Responsável por transformar tokens produzidos pelo Lexer
    em estruturas semânticas do Arbitrium.

    O Parser:
        - identifica comandos;
        - separa argumentos;
        - separa pipelines;
        - interpreta redirecionamentos;
        - resolve comandos no CommandRegistry;
        - executa validators;
        - cria ParsedCommand;
        - cria Redirect;
        - cria ParsedPipeline.

    O Parser NÃO:
        - tokeniza texto;
        - executa comandos;
        - expande variáveis;
        - resolve aliases.
    """

    # ==========================================================
    # PIPELINE
    # ==========================================================

    def parse(
        self,
        tokens: list[Token],
    ) -> ParsedPipeline:

        if not tokens:

            raise TranslationError(
                "Nenhum comando informado."
            )

        command_tokens, redirect = (
            self._extract_redirect(
                tokens,
            )
        )

        segments = self._split_pipeline(
            command_tokens,
        )

        commands = [
            self._parse_command(
                segment,
            )
            for segment in segments
        ]

        return ParsedPipeline(
            commands=commands,
            redirect=redirect,
        )

    # ==========================================================
    # PIPELINE
    # ==========================================================

    @staticmethod
    def _split_pipeline(
        tokens: list[Token],
    ) -> list[list[Token]]:

        segments: list[list[Token]] = []

        current: list[Token] = []

        for token in tokens:

            if token.type == TokenType.PIPE:

                if not current:

                    raise TranslationError(
                        "Pipeline inválido."
                    )

                segments.append(
                    current,
                )

                current = []

                continue

            current.append(token)

        if not current:

            raise TranslationError(
                "Pipeline inválido."
            )

        segments.append(
            current,
        )

        return segments

    # ==========================================================
    # COMMAND
    # ==========================================================

    @staticmethod
    def _parse_command(
        tokens: list[Token],
    ) -> ParsedCommand:

        if not tokens:

            raise TranslationError(
                "Nenhum comando informado."
            )

        command_token = tokens[0]

        if command_token.type != TokenType.WORD:

            raise TranslationError(
                "Comando inválido."
            )

        command_name = command_token.value

        args: list[str] = []

        for token in tokens[1:]:

            if token.type != TokenType.WORD:

                raise TranslationError(
                    f"Token inesperado: '{token.value}'."
                )

            args.append(
                token.value,
            )

        info = CommandRegistry.get(
            command_name.lower(),
        )

        if info is None:

            raise TranslationError(
                f"Comando '{command_name}' não encontrado."
            )

        if info.validator is not None:

            info.validator(args)

        return ParsedCommand(
            info=info,
            args=args,
            raw=" ".join(
                token.value
                for token in tokens
            ),
        )

    # ==========================================================
    # REDIRECTION
    # ==========================================================

    @classmethod
    def _extract_redirect(
        cls,
        tokens: list[Token],
    ) -> tuple[list[Token], Redirect | None]:

        redirect_indexes = [
            index
            for index, token
            in enumerate(tokens)
            if cls._is_redirect(
                token,
            )
        ]

        if not redirect_indexes:

            return tokens, None

        if len(redirect_indexes) > 1:

            raise TranslationError(
                "Mais de um redirecionamento não é permitido."
            )

        index = redirect_indexes[0]

        redirect_token = tokens[index]

        # ------------------------------------------------------
        # O operador não pode ser o primeiro token
        # ------------------------------------------------------

        if index == 0:

            raise TranslationError(
                "Redirecionamento sem comando."
            )

        # ------------------------------------------------------
        # O token seguinte deve ser o destino
        # ------------------------------------------------------

        target_index = index + 1

        if target_index >= len(tokens):

            raise TranslationError(
                "Arquivo de destino não informado."
            )

        target_token = tokens[target_index]

        if target_token.type != TokenType.WORD:

            raise TranslationError(
                "Destino de redirecionamento inválido."
            )

        # ------------------------------------------------------
        # O destino deve ser o último token
        # ------------------------------------------------------

        if target_index != len(tokens) - 1:

            raise TranslationError(
                "Tokens após o redirecionamento não são permitidos."
            )

        command_tokens = tokens[:index]

        redirect = Redirect(
            operator=redirect_token.value,
            target=target_token.value,
        )

        return command_tokens, redirect

    # ==========================================================
    # REDIRECTION TYPE
    # ==========================================================

    @staticmethod
    def _is_redirect(
        token: Token,
    ) -> bool:

        return token.type in {
            TokenType.REDIRECT_OUTPUT,
            TokenType.REDIRECT_APPEND,
            TokenType.REDIRECT_ERROR,
            TokenType.REDIRECT_ERROR_APPEND,
        }