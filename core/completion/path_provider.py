from __future__ import annotations

from core.session import Context

from .path_formatter import PathFormatter
from .path_matcher import PathMatcher
from .path_utils import PathUtils


class PathProvider:

    def complete(
        self,
        prefix: str,
        context: Context,
    ) -> list[str]:
        """
        Retorna sugestões de caminhos para o prefixo informado.
        """

        directory, partial = PathUtils.split(
            prefix,
            context,
        )

        matches = PathMatcher.match(
            directory,
            partial,
        )

        return PathFormatter.format(
            matches,
            context,
        )