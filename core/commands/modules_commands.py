from ..utils import Validators
from .command_info import CommandInfo
from .command_target import CommandTarget
from .target import Target

# ==========================================================
# Módulos e Pacotes
# ==========================================================

MODULES: dict[str, CommandInfo] = {

    "importa": CommandInfo(
        name="importa",
        command=CommandTarget(
            targets={
                Target.POWERSHELL: "Import-Module",
            },
        ),
        description="Carrega um módulo.",
        category="Módulos e pacotes",
        validator=Validators.one_module,
    ),

    "insere": CommandInfo(
        name="insere",
        command=CommandTarget(
            targets={
                Target.POWERSHELL: "Install-Module",
            },
        ),
        description="Instala um módulo.",
        category="Módulos e pacotes",
        validator=Validators.one_module,
    ),

    "modulum": CommandInfo(
        name="modulum",
        command=CommandTarget(
            targets={
                Target.POWERSHELL: "Get-Module",
            },
        ),
        description="Lista os módulos carregados ou disponíveis.",
        category="Módulos e pacotes",
    ),
}


__all__ = [
    "MODULES",
]