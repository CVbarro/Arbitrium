import shlex

from .commands import CommandRegistry, ParsedCommand, ParsedPipeline, Redirect
from .utils import TranslationError
from .wrapper import Wrapper


class Shell(Wrapper):

    def translate(self, raw_input: str) -> ParsedPipeline:
        command_text, redirect = self._parse_redirect(raw_input)

        segments = self._split_respecting_quotes(
            command_text,
            delimiter="|",
        )

        commands = [
            self._parse_command(segment)
            for segment in segments
        ]

        return ParsedPipeline(
            commands=commands,
            redirect=redirect,
                              )

    def _parse_command(self, segment: str) -> ParsedCommand:
        try:
            tokens = shlex.split(segment.strip())
        except ValueError as e:
            raise TranslationError(str(e)) from e

        if not tokens:
            raise TranslationError(
                "Nenhum comando informado."
            )

        cmdlet, *args = tokens

        command = CommandRegistry.get(cmdlet.lower())

        if command is None:
            raise TranslationError(
                f"Comando '{cmdlet}' não encontrado."
            )

        if command.validator:
            command.validator(args)

        return ParsedCommand(
            info=command,
            args=args,
            raw=segment.strip(),
        )

    @staticmethod
    def _split_respecting_quotes(text: str, delimiter: str) -> list[str]:
        try:
            lexer = shlex.shlex(
                text,
                posix=True,
                punctuation_chars=delimiter,
            )

            lexer.whitespace_split = True
            lexer.commenters = ""

            parts = []
            current = []

            for token in lexer:
                if token == delimiter:
                    parts.append(" ".join(current))
                    current = []
                else:
                    current.append(token)

            parts.append(" ".join(current))
            return parts

        except ValueError as e:
            raise TranslationError(str(e)) from e
        
    @staticmethod
    def _parse_redirect(
        text: str,
    ) -> tuple[str, Redirect | None]:

        operators = (
            "2>>",
            "2>",
            ">>",
            ">",
        )

        for operator in operators:

            if operator not in text:
                continue

            command, target = text.rsplit(operator, 1)

            command = command.strip()
            target = target.strip()

            if not target:
                raise TranslationError(
                    "Arquivo de destino não informado."
                )

            return (
                command,
                Redirect(
                    operator=operator,
                    target=target,
                ),
            )

        return text, None