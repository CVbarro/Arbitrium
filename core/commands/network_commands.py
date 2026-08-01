from ..utils import Validators
from .command_info import CommandInfo

# ==========================================================
# Sistema e Rede
# ==========================================================

NETWORK: dict[str, CommandInfo] = {

    "nexus": CommandInfo(
        name="nexus",
        powershell="Test-NetConnection",
        description="Testa conectividade de rede com um host.",
        category="Sistema e rede",
        validator=Validators.one_host,
    ),

    "voca": CommandInfo(
        name="voca",
        powershell="Invoke-WebRequest",
        description="Faz uma requisição HTTP.",
        category="Sistema e rede",
    ),

    "vocamet": CommandInfo(
        name="vocamet",
        powershell="Invoke-RestMethod",
        description="Faz chamadas a APIs REST.",
        category="Sistema e rede",
    ),
}


__all__ = [
    "NETWORK",
]