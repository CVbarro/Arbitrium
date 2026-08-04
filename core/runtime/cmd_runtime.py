from __future__ import annotations

from .runtime import Runtime


class CmdRuntime(Runtime):

    @property
    def launcher(self) -> list[str]:
        return [
            "cmd", 
            "/c"
        ]

    @property
    def name(self) -> str:
        return "CMD"