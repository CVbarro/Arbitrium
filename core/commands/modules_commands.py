from ..utils import Validators
from .command_info import CommandInfo

# ==========================================================
# Módulos e Pacotes
# ==========================================================

MODULES: dict[str, CommandInfo] = {

    "importa": CommandInfo(
        name="importa",
        powershell="Import-Module",
        description="Carrega um módulo.",
        category="Módulos e pacotes",
        validator=Validators.one_module,
    ),

    "insere": CommandInfo(
        name="insere",
        powershell="Install-Module",
        description="Instala um módulo.",
        category="Módulos e pacotes",
        validator=Validators.one_module,
    ),

    "modulum": CommandInfo(
        name="modulum",
        powershell="Get-Module",
        description="Lista os módulos carregados ou disponíveis.",
        category="Módulos e pacotes",
    ),
}


__all__ = [
    "MODULES",
]