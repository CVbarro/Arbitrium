from .builtin_name import BuiltinName
from .command_info import CommandInfo
from .command_target import CommandTarget
from .target import Target

# ==========================================================
# Shell
# ==========================================================

SHELL: dict[str, CommandInfo] = {

    "historia": CommandInfo(
        name="historia",
        command=CommandTarget(
            targets={
                Target.POWERSHELL: "",
            },
        ),
        description="Exibe o histórico de comandos da sessão.",
        category="Shell",
        builtin=BuiltinName.HISTORY,
    ),

    "purga": CommandInfo(
        name="purga",
        description="Limpa a tela.",
        category="Shell",
        builtin=BuiltinName.CLEAR,
    ),

    "exi": CommandInfo(
        name="exi",
        description="Encerra a sessão do Arbitrium.",
        category="Shell",
        builtin=BuiltinName.EXIT,
    ),
}


__all__ = [
    "SHELL",
]