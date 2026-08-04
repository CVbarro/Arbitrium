from ..utils import Validators
from .command_info import CommandInfo
from .command_target import CommandTarget
from .target import Target

# ==========================================================
# Sistema e Rede
# ==========================================================

NETWORK: dict[str, CommandInfo] = {

    "nexus": CommandInfo(
        name="nexus",
        command=CommandTarget(
            targets={
                Target.POWERSHELL: "Test-NetConnection",
            },
        ),
        description="Testa conectividade de rede com um host.",
        category="Sistema e rede",
        validator=Validators.one_host,
    ),

    "voca": CommandInfo(
        name="voca",
        command=CommandTarget(
            targets={
                Target.POWERSHELL: "Invoke-WebRequest",
            },
        ),
        description="Faz uma requisição HTTP.",
        category="Sistema e rede",
    ),

    "vocamet": CommandInfo(
        name="vocamet",
        command=CommandTarget(
            targets={
                Target.POWERSHELL: "Invoke-RestMethod",
            },
        ),
        description="Faz chamadas a APIs REST.",
        category="Sistema e rede",
    ),
}


__all__ = [
    "NETWORK",
]