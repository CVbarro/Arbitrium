from .command_info import CommandInfo
from .command_target import CommandTarget
from .target import Target

# ==========================================================
# Sistema
# ==========================================================

SYSTEM: dict[str, CommandInfo] = {

    "eventum": CommandInfo(
        name="eventum",
        command=CommandTarget(
            targets={
                Target.POWERSHELL: "Get-WinEvent",
            },
        ),
        description="Consulta logs de eventos do Windows.",
        category="Sistema",
    ),

    "actorum": CommandInfo(
        name="actorum",
        command=CommandTarget(
            targets={
                Target.POWERSHELL: "Get-EventLog",
            },
        ),
        description="Consulta logs de eventos clássicos do Windows.",
        category="Sistema",
    ),
}


__all__ = [
    "SYSTEM",
]