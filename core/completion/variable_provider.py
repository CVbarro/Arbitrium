from __future__ import annotations

from core.session import Context


class VariableProvider:

    def complete(
        self,
        prefix: str,
        context: Context,
    ) -> list[str]:
        """
        Retorna sugestões de variáveis de ambiente.

        Exemplo:
            %USE  -> %USERPROFILE%
        """

        prefix = prefix.strip()

        if not prefix:
            return []

        prefix = prefix.removeprefix("%").lower()

        matches = [
            f"%{name}%"
            for name in context.env
            if name.lower().startswith(prefix)
        ]

        return sorted(matches)