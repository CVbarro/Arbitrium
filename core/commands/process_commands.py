from ..utils import Validators
from .command_info import CommandInfo
from .command_target import CommandTarget
from .target import Target

# ==========================================================
# Processos e Serviços
# ==========================================================

PROCESS: dict[str, CommandInfo] = {

    "operae": CommandInfo(
        name="operae",
        command=CommandTarget(
            targets={
                Target.POWERSHELL: "Get-Process",
            },
        ),
        description="Lista os processos em execução no sistema.",
        category="Processos e serviços",
    ),

    "siste": CommandInfo(
        name="siste",
        command=CommandTarget(
            targets={
                Target.POWERSHELL: "Stop-Process",
            },
        ),
        description="Encerra (mata) um processo em execução.",
        category="Processos e serviços",
        validator=Validators.one_process,
    ),

    "servitia": CommandInfo(
        name="servitia",
        command=CommandTarget(
            targets={
                Target.POWERSHELL: "Get-Service",
            },
        ),
        description="Lista os serviços do Windows e seus status.",
        category="Processos e serviços",
    ),

    "incipe": CommandInfo(
        name="incipe",
        command=CommandTarget(
            targets={
                Target.POWERSHELL: "Start-Service",
            },
        ),
        description="Inicia um serviço do Windows.",
        category="Processos e serviços",
        validator=Validators.one_service,
    ),

    "sistes": CommandInfo(
        name="sistes",
        command=CommandTarget(
            targets={
                Target.POWERSHELL: "Stop-Service",
            },
        ),
        description="Para um serviço do Windows.",
        category="Processos e serviços",
        validator=Validators.one_service,
    ),
}


__all__ = [
    "PROCESS",
]