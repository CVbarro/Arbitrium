from __future__ import annotations

from .alias_registry import AliasRegistry


class AliasResolver:
    """
    Resolve aliases antes do parser.

    Apenas o primeiro token da linha pode ser um alias.
    """

    @staticmethod
    def resolve(
        raw_input: str,
    ) -> str:

        raw_input = raw_input.strip()

        if not raw_input:
            return raw_input

        parts = raw_input.split(
            maxsplit=1,
        )

        alias = parts[0]

        command = AliasRegistry.get(alias)

        if command is None:
            return raw_input

        if len(parts) == 1:
            return command

        return f"{command} {parts[1]}"