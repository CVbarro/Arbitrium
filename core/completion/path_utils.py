from __future__ import annotations

import os
from pathlib import Path

from core.session import Context


class PathUtils:

    @staticmethod
    def normalize(path: str) -> str:
        """
        Remove aspas, expande variáveis de ambiente,
        '~' e normaliza separadores.
        """

        path = path.strip()

        if (
            len(path) >= 2
            and path[0] == path[-1]
            and path[0] in ("'", '"')
        ):
            path = path[1:-1]

        path = os.path.expandvars(path)
        path = os.path.expanduser(path)

        return os.path.normpath(path)

    @staticmethod
    def resolve(
        path: str,
        context: Context,
    ) -> Path:
        """
        Converte um caminho relativo em absoluto.
        """

        normalized = PathUtils.normalize(path)

        candidate = Path(normalized)

        if candidate.is_absolute():
            return candidate

        return (context.cwd / candidate).resolve()

    @staticmethod
    def split(
        path: str,
        context: Context,
    ) -> tuple[Path, str]:
        """
        Retorna:

            diretório onde procurar
            +
            prefixo digitado.
        """

        # Detecta se o usuário terminou com separador
        is_directory = path.endswith(("/", "\\"))

        normalized = PathUtils.normalize(path)

        candidate = Path(normalized)

        if is_directory:

            if candidate.is_absolute():
                base = candidate
            else:
                base = (context.cwd / candidate).resolve()

            prefix = ""

            return base, prefix

        if candidate.is_absolute():
            base = candidate.parent
        else:
            base = (context.cwd / candidate.parent).resolve()

        prefix = candidate.name

        return base, prefix

    @staticmethod
    def is_relative(path: str) -> bool:
        return not Path(path).is_absolute()

    @staticmethod
    def is_absolute(path: str) -> bool:
        return Path(path).is_absolute()