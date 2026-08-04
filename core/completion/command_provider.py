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

        return sorted(
            command_name
            for command_name in CommandRegistry.all().keys()
            if command_name.startswith(prefix)
        )