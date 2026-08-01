from ..utils import Validators
from .command_info import CommandInfo

# ==========================================================
# Processos e Serviços
# ==========================================================

PROCESS: dict[str, CommandInfo] = {

    "operae": CommandInfo(
        name="operae",
        powershell="Get-Process",
        description="Lista os processos em execução no sistema.",
        category="Processos e serviços",
    ),

    "siste": CommandInfo(
        name="siste",
        powershell="Stop-Process",
        description="Encerra (mata) um processo em execução.",
        category="Processos e serviços",
        validator=Validators.one_process,
    ),

    "servitia": CommandInfo(
        name="servitia",
        powershell="Get-Service",
        description="Lista os serviços do Windows e seus status.",
        category="Processos e serviços",
    ),

    "incipe": CommandInfo(
        name="incipe",
        powershell="Start-Service",
        description="Inicia um serviço do Windows.",
        category="Processos e serviços",
        validator=Validators.one_service,
    ),

    "sistes": CommandInfo(
        name="sistes",
        powershell="Stop-Service",
        description="Para um serviço do Windows.",
        category="Processos e serviços",
        validator=Validators.one_service,
    ),
}


__all__ = [
    "PROCESS",
]