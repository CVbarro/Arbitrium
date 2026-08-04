from __future__ import annotations

from .runtime import Runtime


class PowerShellRuntime(Runtime):

    @property
    def launcher(self) -> list[str]:
        return [
            "powershell",
            "-Command",
        ]

    @property
    def name(self) -> str:
        return "PowerShell"