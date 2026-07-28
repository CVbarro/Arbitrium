from __future__ import annotations

from pathlib import Path


class PathMatcher:

    @staticmethod
    def match(
        directory: Path,
        prefix: str,
    ) -> list[Path]:
        """
        Procura arquivos e diretórios cujo nome
        começa com o prefixo informado.
        """

        if not directory.exists():
            return []

        if not directory.is_dir():
            return []

        prefix = prefix.lower()

        try:
            entries = sorted(
                directory.iterdir(),
                key=lambda path: (
                    not path.is_dir(),
                    path.name.lower(),
                ),
            )

        except OSError:
            return []

        return [
            entry
            for entry in entries
            if entry.name.lower().startswith(prefix)
        ]