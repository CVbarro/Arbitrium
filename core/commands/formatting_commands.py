from .command_info import CommandInfo

# ==========================================================
# Formatação e Ajuda
# ==========================================================

FORMATTING: dict[str, CommandInfo] = {

    "tabula": CommandInfo(
        name="tabula",
        powershell="Format-Table",
        description="Exibe a saída em formato de tabela.",
        category="Formatação e ajuda",
    ),

    "indicem": CommandInfo(
        name="indicem",
        powershell="Format-List",
        description="Exibe a saída em formato de lista.",
        category="Formatação e ajuda",
    ),

    "chartam": CommandInfo(
        name="chartam",
        powershell="Out-File",
        description="Salva a saída em um arquivo.",
        category="Formatação e ajuda",
    ),

    "auxilium": CommandInfo(
        name="auxilium",
        powershell="Get-Help",
        description="Mostra a documentação de um comando.",
        category="Formatação e ajuda",
    ),

    "mandatum": CommandInfo(
        name="mandatum",
        powershell="Get-Command",
        description="Lista os comandos disponíveis.",
        category="Formatação e ajuda",
    ),

    "membrum": CommandInfo(
        name="membrum",
        powershell="Get-Member",
        description="Mostra propriedades e métodos de um objeto.",
        category="Formatação e ajuda",
    ),
}


__all__ = [
    "FORMATTING",
]