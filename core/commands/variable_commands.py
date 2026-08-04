from ..utils import Validators
from .builtin_name import BuiltinName
from .command_info import CommandInfo
from .command_target import CommandTarget
from .target import Target

# ==========================================================
# Variáveis e Objetos
# ==========================================================

VARIABLES: dict[str, CommandInfo] = {

    "ponevar": CommandInfo(
        name="ponevar",
        command=CommandTarget(
            targets={
                Target.POWERSHELL: "Set-Variable",
            },
        ),
        description="Define ou altera o valor de uma variável.",
        category="Variáveis e objetos",
        builtin=BuiltinName.EXPORT,
    ),

    "removevar": CommandInfo(
        name="removevar",
        command=CommandTarget(
            targets={
                Target.POWERSHELL: "Remove-Variable",
            },
        ),
        description="Remove uma variável.",
        category="Variáveis e objetos",
        validator=Validators.one_variable,
        builtin=BuiltinName.UNSET,
    ),

    "variabilis": CommandInfo(
        name="variabilis",
        command=CommandTarget(
            targets={
                Target.POWERSHELL: "Get-Variable",
            },
        ),
        description="Mostra o valor de variáveis do PowerShell.",
        category="Variáveis e objetos",
        builtin=BuiltinName.VARIABLES,
    ),
}


__all__ = [
    "VARIABLES",
]