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

        command_text, redirect = self._parse_redirect(raw_input)

        segments = self._split_pipeline(
            command_text,
        )

        commands: list[ParsedCommand] = []

        for segment in segments:

            resolved = AliasResolver.resolve(segment)

            commands.append(
                self._parse_command(resolved)
            )

        return ParsedPipeline(
            commands=commands,
            redirect=redirect,
        )

    def _parse_command(
        self,
        segment: str,
    ) -> ParsedCommand:

        tokens = self._tokenize(segment.strip())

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
    def _split_pipeline(text: str) -> list[str]:
        """
        Divide um pipeline em comandos.

        Exemplo:

            lege a.txt | quaere abc | chartam out.txt

        Resultado:

            [
                "lege a.txt",
                "quaere abc",
                "chartam out.txt",
            ]

        O caractere '|' dentro de aspas é ignorado.
        """

        commands: list[str] = []
        current: list[str] = []

        quote: str | None = None

        for char in text:

            # Dentro de aspas
            if quote is not None:

                if char == quote:
                    quote = None

                current.append(char)
                continue

            # Início de aspas
            if char in ("'", '"'):
                quote = char
                current.append(char)
                continue

            # Separador de pipeline
            if char == "|":

                command = "".join(current).strip()

                if not command:
                    raise TranslationError(
                        "Pipeline inválido."
                    )

                commands.append(command)
                current.clear()

                continue

            current.append(char)

        if quote is not None:
            raise TranslationError(
                "Aspas não fechadas."
            )

        command = "".join(current).strip()

        if command:
            commands.append(command)

        return commands

    @staticmethod
    def _tokenize(command: str) -> list[str]:
        """
        Divide um comando em tokens.

        Regras:
        - Preserva '\\' (caminhos Windows).
        - Aceita aspas simples e duplas.
        - Remove as aspas do resultado.
        - Espaços fora das aspas separam argumentos.
        """

        tokens: list[str] = []
        current: list[str] = []

        quote: str | None = None

        for char in command:

            # Estamos dentro de uma string
            if quote is not None:

                if char == quote:
                    quote = None
                else:
                    current.append(char)

                continue

            # Início de aspas
            if char in ("'", '"'):
                quote = char
                continue

            # Separador de argumentos
            if char.isspace():

                if current:
                    tokens.append("".join(current))
                    current.clear()

                continue

            # Caractere comum
            current.append(char)

        # Aspas não fechadas
        if quote is not None:
            raise TranslationError(
                "Aspas não fechadas."
            )

        # Último token
        if current:
            tokens.append("".join(current))

        return tokens

        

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