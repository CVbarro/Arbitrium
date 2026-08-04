from .command_info import CommandInfo
from .command_target import CommandTarget
from .target import Target

# ==========================================================
# Formatação e Ajuda
# ==========================================================

FORMATTING: dict[str, CommandInfo] = {

    "tabula": CommandInfo(
        name="tabula",
        command=CommandTarget(
            targets={
                Target.POWERSHELL: "Format-Table",
            },
        ),
        description="Exibe a saída em formato de tabela.",
        category="Formatação e ajuda",
    ),

    "indicem": CommandInfo(
        name="indicem",
        command=CommandTarget(
            targets={
                Target.POWERSHELL: "Format-List",
            },
        ),
        description="Exibe a saída em formato de lista.",
        category="Formatação e ajuda",
    ),

    "chartam": CommandInfo(
        name="chartam",
        command=CommandTarget(
            targets={
                Target.POWERSHELL: "Out-File",
            },
        ),
        description="Salva a saída em um arquivo.",
        category="Formatação e ajuda",
    ),

    "auxilium": CommandInfo(
        name="auxilium",
        command=CommandTarget(
            targets={
                Target.POWERSHELL: "Get-Help",
            },
        ),
        description="Mostra a documentação de um comando.",
        category="Formatação e ajuda",
    ),

    "mandatum": CommandInfo(
        name="mandatum",
        command=CommandTarget(
            targets={
                Target.POWERSHELL: "Get-Command",
            },
        ),
        description="Lista os comandos disponíveis.",
        category="Formatação e ajuda",
    ),

    "membrum": CommandInfo(
        name="membrum",
        command=CommandTarget(
            targets={
                Target.POWERSHELL: "Get-Member",
            },
        ),
        description="Mostra propriedades e métodos de um objeto.",
        category="Formatação e ajuda",
    ),
}


__all__ = [
    "FORMATTING",
]