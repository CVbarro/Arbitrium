from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

from core.utils import TranslationError


class TokenType(Enum):
    WORD = "WORD"

    PIPE = "PIPE"

    REDIRECT_OUTPUT = "REDIRECT_OUTPUT"
    REDIRECT_APPEND = "REDIRECT_APPEND"

    REDIRECT_ERROR = "REDIRECT_ERROR"
    REDIRECT_ERROR_APPEND = "REDIRECT_ERROR_APPEND"


@dataclass(frozen=True)
class Token:
    """
    Representa uma unidade léxica da entrada do usuário.
    """

    type: TokenType
    value: str


class Lexer:
    """
    Responsável exclusivamente pela análise léxica da entrada.

    O Lexer:
        - identifica palavras;
        - identifica pipelines;
        - identifica operadores de redirecionamento;
        - remove delimitadores de aspas.

    O Lexer NÃO:
        - resolve comandos;
        - consulta o CommandRegistry;
        - executa validators;
        - resolve aliases;
        - expande variáveis;
        - cria ParsedCommand;
        - cria Redirect;
        - executa comandos.
    """

    _REDIRECTS = (
        ("2>>", TokenType.REDIRECT_ERROR_APPEND),
        ("2>", TokenType.REDIRECT_ERROR),
        (">>", TokenType.REDIRECT_APPEND),
        (">", TokenType.REDIRECT_OUTPUT),
    )

    # ==========================================================
    # TOKENIZE
    # ==========================================================

    def tokenize(
        self,
        text: str,
    ) -> list[Token]:

        text = text.strip()

        if not text:
            raise TranslationError(
                "Nenhum comando informado."
            )

        tokens: list[Token] = []

        current: list[str] = []

        quote: str | None = None

        # Indica que existe um token em construção.
        #
        # Isso é importante para diferenciar:
        #
        #     echo
        #
        # de:
        #
        #     echo ""
        #
        # No segundo caso precisamos preservar
        # o WORD vazio.
        token_started = False

        index = 0

        while index < len(text):

            char = text[index]

            # ==================================================
            # DENTRO DE ASPAS
            # ==================================================

            if quote is not None:

                if char == quote:
                    quote = None

                else:
                    current.append(char)

                token_started = True

                index += 1
                continue

            # ==================================================
            # ABERTURA DE ASPAS
            # ==================================================

            if char in ("'", '"'):

                quote = char
                token_started = True

                index += 1
                continue

            # ==================================================
            # ESPAÇO
            # ==================================================

            if char.isspace():

                self._flush_word(
                    tokens,
                    current,
                    token_started,
                )

                token_started = False

                index += 1
                continue

            # ==================================================
            # PIPE
            # ==================================================

            if char == "|":

                self._flush_word(
                    tokens,
                    current,
                    token_started,
                )

                token_started = False

                tokens.append(
                    Token(
                        type=TokenType.PIPE,
                        value="|",
                    )
                )

                index += 1
                continue

            # ==================================================
            # REDIRECIONAMENTO
            # ==================================================

            redirect = self._match_redirect(
                text,
                index,
            )

            if redirect is not None:

                token_type, operator = redirect

                self._flush_word(
                    tokens,
                    current,
                    token_started,
                )

                token_started = False

                tokens.append(
                    Token(
                        type=token_type,
                        value=operator,
                    )
                )

                index += len(operator)
                continue

            # ==================================================
            # WORD
            # ==================================================

            current.append(char)

            token_started = True

            index += 1

        # ======================================================
        # ASPAS NÃO FECHADAS
        # ======================================================

        if quote is not None:

            raise TranslationError(
                "Aspas não fechadas."
            )

        # ======================================================
        # ÚLTIMO TOKEN
        # ======================================================

        self._flush_word(
            tokens,
            current,
            token_started,
        )

        # ======================================================
        # SEGURANÇA
        # ======================================================

        if not tokens:

            raise TranslationError(
                "Nenhum comando informado."
            )

        return tokens

    # ==========================================================
    # WORD
    # ==========================================================

    @staticmethod
    def _flush_word(
        tokens: list[Token],
        current: list[str],
        token_started: bool,
    ) -> None:

        if not token_started:
            return

        tokens.append(
            Token(
                type=TokenType.WORD,
                value="".join(current),
            )
        )

        current.clear()

    # ==========================================================
    # REDIRECT
    # ==========================================================

    @classmethod
    def _match_redirect(
        cls,
        text: str,
        index: int,
    ) -> tuple[TokenType, str] | None:

        for operator, token_type in cls._REDIRECTS:

            if text.startswith(
                operator,
                index,
            ):
                return (
                    token_type,
                    operator,
                )

        return None