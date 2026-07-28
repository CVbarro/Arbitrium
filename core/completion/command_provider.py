from __future__ import annotations

from core.commands import CommandRegistry


class CommandProvider:

    def complete(
        self,
        prefix: str,
    ) -> list[str]:
        """
        Retorna os comandos cujo nome começa com o prefixo informado.
        """

        prefix = prefix.lower().strip()

        matches = [
            command
            for command in CommandRegistry.COMMANDS
            if command.startswith(prefix)
        ]

        return sorted(matches)