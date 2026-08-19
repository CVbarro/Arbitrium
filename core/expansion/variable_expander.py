from __future__ import annotations

import re

from core.session import Context


class VariableExpander:

    _PATTERN = re.compile(
        r"\$(?:\{([A-Za-z_][A-Za-z0-9_]*)\}|([A-Za-z_][A-Za-z0-9_]*))"
    )

    def expand(
        self,
        value: str,
        context: Context,
    ) -> str:

        def replace(
            match: re.Match[str],
        ) -> str:

            name = (
                match.group(1)
                or match.group(2)
            )

            return context.env.get(
                name,
                "",
            )

        return self._PATTERN.sub(
            replace,
            value,
        )