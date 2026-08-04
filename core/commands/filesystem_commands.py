from ..utils import Validators
from .builtin_name import BuiltinName
from .command_info import CommandInfo
from .command_target import CommandTarget
from .target import Target

# ==========================================================
# Navegação e Arquivos
# ==========================================================

FILESYSTEM: dict[str, CommandInfo] = {

    "filii": CommandInfo(
        name="filii",
        command=CommandTarget(
            targets={
                Target.POWERSHELL: "Get-ChildItem",
            },
        ),
        description="Lista arquivos e diretórios.",
        category="Navegação e arquivos",
    ),

    "loco": CommandInfo(
        name="loco",
        command=CommandTarget(
            targets={
                Target.POWERSHELL: "Set-Location",
            },
        ),
        description="Altera o diretório atual.",
        category="Navegação e arquivos",
        validator=Validators.one_path,
        builtin=BuiltinName.CD,
    ),

    "ubi": CommandInfo(
        name="ubi",
        command=CommandTarget(
            targets={
                Target.POWERSHELL: "Get-Location",
            },
        ),
        description="Mostra qual é o diretório atual.",
        category="Navegação e arquivos",
        validator=Validators.no_args,
        builtin=BuiltinName.PWD,
    ),

    "copia": CommandInfo(
        name="copia",
        command=CommandTarget(
            targets={
                Target.POWERSHELL: "Copy-Item",
            },
        ),
        description="Copia arquivos ou pastas de um local para outro.",
        category="Navegação e arquivos",
    ),

    "move": CommandInfo(
        name="move",
        command=CommandTarget(
            targets={
                Target.POWERSHELL: "Move-Item",
            },
        ),
        description="Move ou renomeia arquivos e pastas.",
        category="Navegação e arquivos",
    ),

    "tolle": CommandInfo(
        name="tolle",
        command=CommandTarget(
            targets={
                Target.POWERSHELL: "Remove-Item",
            },
        ),
        description="Remove (apaga) arquivos ou pastas.",
        category="Navegação e arquivos",
    ),

    "novum": CommandInfo(
        name="novum",
        command=CommandTarget(
            targets={
                Target.POWERSHELL: "New-Item",
            },
        ),
        description="Cria um novo arquivo, pasta ou outro tipo de item.",
        category="Navegação e arquivos",
    ),

    "proba": CommandInfo(
        name="proba",
        command=CommandTarget(
            targets={
                Target.POWERSHELL: "Test-Path",
            },
        ),
        description="Verifica se um caminho/arquivo existe.",
        category="Navegação e arquivos",
        validator=Validators.one_path,
    ),
}


__all__ = [
    "FILESYSTEM",
]