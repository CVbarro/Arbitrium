from ..utils import Validators
from .command_info import CommandInfo

# ==========================================================
# Conteúdo de Arquivos
# ==========================================================

FILE_CONTENT: dict[str, CommandInfo] = {

    "lege": CommandInfo(
        name="lege",
        powershell="Get-Content",
        description="Lê e exibe o conteúdo de um arquivo.",
        category="Conteúdo de arquivos",
        validator=Validators.one_path,
    ),

    "quaere": CommandInfo(
        name="quaere",
        powershell="Select-String",
        description="Busca um texto/padrão dentro de arquivos (como grep).",
        category="Conteúdo de arquivos",
    ),
}


__all__ = [
    "FILE_CONTENT",
]