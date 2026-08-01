from .command_info import CommandInfo

# ==========================================================
# Sistema
# ==========================================================

SYSTEM: dict[str, CommandInfo] = {

    "eventum": CommandInfo(
        name="eventum",
        powershell="Get-WinEvent",
        description="Consulta logs de eventos do Windows.",
        category="Sistema",
    ),

    "actorum": CommandInfo(
        name="actorum",
        powershell="Get-EventLog",
        description="Consulta logs de eventos clássicos do Windows.",
        category="Sistema",
    ),
}


__all__ = [
    "SYSTEM",
]