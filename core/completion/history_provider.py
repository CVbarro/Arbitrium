from __future__ import annotations

from core.session import Context


class HistoryProvider:

    def complete(
        self,
        prefix: str,
        context: Context,
    ) -> list[str]:
        """
        Retorna comandos do histórico que iniciam
        com o prefixo informado.
        """

        prefix = prefix.lower()

        matches: list[str] = []

        seen: set[str] = set()

        # percorre do mais recente para o mais antigo
        for command in reversed(context.history):

            if not command.lower().startswith(prefix):
                continue

            if command in seen:
                continue

            seen.add(command)
            matches.append(command)

        return matches