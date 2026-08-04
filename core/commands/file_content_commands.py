from ..utils import Validators
from .command_info import CommandInfo
from .command_target import CommandTarget
from .target import Target

# ==========================================================
# Conteúdo de Arquivos
# ==========================================================

FILE_CONTENT: dict[str, CommandInfo] = {

    "lege": CommandInfo(
        name="lege",
        command=CommandTarget(
            targets={
                Target.POWERSHELL: "Get-Content",
            },
        ),
        description="Lê e exibe o conteúdo de um arquivo.",
        category="Conteúdo de arquivos",
        validator=Validators.one_path,
    ),

    "quaere": CommandInfo(
        name="quaere",
        command=CommandTarget(
            targets={
                Target.POWERSHELL: "Select-String",
            },
        ),
        description="Busca um texto/padrão dentro de arquivos (como grep).",
        category="Conteúdo de arquivos",
    ),
}


__all__ = [
    "FILE_CONTENT",
]