from ..utils import Validators
from .command_info import CommandInfo

# ==========================================================
# Navegação e Arquivos
# ==========================================================

FILESYSTEM: dict[str, CommandInfo] = {

    "filii": CommandInfo(
        name="filii",
        powershell="Get-ChildItem",
        description="Lista arquivos e diretórios.",
        category="Navegação e arquivos",
    ),

    "loco": CommandInfo(
        name="loco",
        powershell="Set-Location",
        description="Altera o diretório atual.",
        category="Navegação e arquivos",
        validator=Validators.one_path,
        builtin="cd",
    ),

    "ubi": CommandInfo(
        name="ubi",
        powershell="Get-Location",
        description="Mostra qual é o diretório atual.",
        category="Navegação e arquivos",
        validator=Validators.no_args,
        builtin="pwd",
    ),

    "copia": CommandInfo(
        name="copia",
        powershell="Copy-Item",
        description="Copia arquivos ou pastas de um local para outro.",
        category="Navegação e arquivos",
    ),

    "move": CommandInfo(
        name="move",
        powershell="Move-Item",
        description="Move ou renomeia arquivos e pastas.",
        category="Navegação e arquivos",
    ),

    "tolle": CommandInfo(
        name="tolle",
        powershell="Remove-Item",
        description="Remove (apaga) arquivos ou pastas.",
        category="Navegação e arquivos",
    ),

    "novum": CommandInfo(
        name="novum",
        powershell="New-Item",
        description="Cria um novo arquivo, pasta ou outro tipo de item.",
        category="Navegação e arquivos",
    ),

    "proba": CommandInfo(
        name="proba",
        powershell="Test-Path",
        description="Verifica se um caminho/arquivo existe.",
        category="Navegação e arquivos",
        validator=Validators.one_path,
    ),
}


__all__ = [
    "FILESYSTEM",
]