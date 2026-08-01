from ..utils import Validators
from .command_info import CommandInfo

# ==========================================================
# Variáveis e Objetos
# ==========================================================

VARIABLES: dict[str, CommandInfo] = {

    "ponevar": CommandInfo(
        name="ponevar",
        powershell="Set-Variable",
        description="Define ou altera o valor de uma variável.",
        category="Variáveis e objetos",
        builtin="export",
    ),

    "removevar": CommandInfo(
        name="removevar",
        powershell="Remove-Variable",
        description="Remove uma variável.",
        category="Variáveis e objetos",
        validator=Validators.one_variable,
        builtin="unset",
    ),

    "variabilis": CommandInfo(
        name="variabilis",
        powershell="Get-Variable",
        description="Mostra o valor de variáveis do PowerShell.",
        category="Variáveis e objetos",
        builtin="variables",
    ),
}


__all__ = [
    "VARIABLES",
]