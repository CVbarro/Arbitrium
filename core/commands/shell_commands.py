from .command_info import CommandInfo

# ==========================================================
# Shell
# ==========================================================

SHELL: dict[str, CommandInfo] = {

    "historia": CommandInfo(
        name="historia",
        powershell="",
        description="Exibe o histórico de comandos da sessão.",
        category="Shell",
        builtin="history",
    ),

    "purga": CommandInfo(
        name="purga",
        powershell="",
        description="Limpa a tela.",
        category="Shell",
        builtin="clear",
    ),

    "exi": CommandInfo(
        name="exi",
        powershell="",
        description="Encerra a sessão do Arbitrium.",
        category="Shell",
        builtin="exit",
    ),
}


__all__ = [
    "SHELL",
]