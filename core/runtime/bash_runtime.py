from __future__ import annotations

from .runtime import Runtime


class BashRuntime(Runtime):

    @property
    def launcher(self) -> list[str]:
        return [
            "bash", 
            "-c"
        ]

    @property
    def name(self) -> str:
        return "Bash"