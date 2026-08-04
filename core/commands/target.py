from __future__ import annotations

from enum import StrEnum


class Target(StrEnum):

    POWERSHELL = "powershell"

    BASH = "bash"

    CMD = "cmd"