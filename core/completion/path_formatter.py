from __future__ import annotations

from pathlib import Path

from core.session import Context


class PathFormatter:

    @staticmethod
    def format(
        paths: list[Path],
        context: Context,
    ) -> list[str]:
        """
        Converte objetos Path em sugestões de texto.
        """

        suggestions: list[str] = []

        for path in sorted(
            paths,
            key=lambda p: PathFormatter._sort_key(
                p,
                context,
            ),
        ):

            try:
                display = path.relative_to(context.cwd)
            except ValueError:
                display = path

            text = display.as_posix()

            if path.is_dir():
                text += "/"

            suggestions.append(text)

        return suggestions

    @staticmethod
    def _sort_key(
        path: Path,
        context: Context,
    ) -> tuple[int, str]:

        try:
            display = path.relative_to(context.cwd).as_posix().lower()
        except ValueError:
            display = path.as_posix().lower()

        return (
            0 if path.is_dir() else 1,
            display,
        )