from .alias import AliasResolver
from .commands import (
    CommandRegistry,
    ParsedCommand,
    ParsedPipeline,
    Redirect,
)
from .utils import TranslationError
from .wrapper import Wrapper


class Shell(Wrapper):

    def translate(
        self,
        raw_input: str,
    ) -> ParsedPipeline:

        raw_input = raw_input.strip()

        if not raw_input:
            raise TranslationError(
                "Nenhum comando informado."
            )

        command_text, redirect = self._parse_redirection(raw_input)

        segments = self._split_pipeline(
            command_text,
        )

        commands: list[ParsedCommand] = []

        for segment in segments:

            resolved = AliasResolver.resolve(segment)

            commands.append(
                self._parse_segment(resolved)
            )

        return ParsedPipeline(
            commands=commands,
            redirect=redirect,
        )

    def _parse_segment(
        self,
        segment: str,
    ) -> ParsedCommand:

        tokens = self._tokenize(segment.strip())

        if not tokens:
            raise TranslationError(
                "Nenhum comando informado."
            )

        command_name, *args = tokens

        info = CommandRegistry.get(
            command_name.lower(),
        )

        if info is None:
            raise TranslationError(
                f"Comando '{command_name}' não encontrado."
            )

        if info.validator:
            info.validator(args)

        return ParsedCommand(
            info=info,
            args=args,
            raw=segment.strip(),
        )

    @staticmethod
    def _split_pipeline(text: str) -> list[str]:

        commands: list[str] = []
        current: list[str] = []

        quote: str | None = None

        for char in text:

            if quote is not None:

                if char == quote:
                    quote = None

                current.append(char)
                continue

            if char in ("'", '"'):
                quote = char
                current.append(char)
                continue

            if char == "|":

                segment = "".join(current).strip()

                if not segment:
                    raise TranslationError(
                        "Pipeline inválido."
                    )

                commands.append(segment)
                current.clear()
                continue

            current.append(char)

        if quote is not None:
            raise TranslationError(
                "Aspas não fechadas."
            )

        segment = "".join(current).strip()

        if segment:
            commands.append(segment)

        return commands

    @staticmethod
    def _tokenize(command: str) -> list[str]:

        tokens: list[str] = []
        current: list[str] = []

        quote: str | None = None

        for char in command:

            if quote is not None:

                if char == quote:
                    quote = None
                else:
                    current.append(char)

                continue

            if char in ("'", '"'):
                quote = char
                continue

            if char.isspace():

                if current:
                    tokens.append("".join(current))
                    current.clear()

                continue

            current.append(char)

        if quote is not None:
            raise TranslationError(
                "Aspas não fechadas."
            )

        if current:
            tokens.append("".join(current))

        return tokens

    @staticmethod
    def _parse_redirection(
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