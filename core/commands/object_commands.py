from .command_info import CommandInfo
from .command_target import CommandTarget
from .target import Target

# ==========================================================
# Objetos e Pipeline
# ==========================================================

OBJECTS: dict[str, CommandInfo] = {

    "ubires": CommandInfo(
        name="ubires",
        command=CommandTarget(
            targets={
                Target.POWERSHELL: "Where-Object",
            },
        ),
        description="Filtra objetos de uma coleção com base em uma condição.",
        category="Objetos e pipeline",
    ),

    "elige": CommandInfo(
        name="elige",
        command=CommandTarget(
            targets={
                Target.POWERSHELL: "Select-Object",
            },
        ),
        description="Seleciona propriedades específicas de um objeto.",
        category="Objetos e pipeline",
    ),

    "ordina": CommandInfo(
        name="ordina",
        command=CommandTarget(
            targets={
                Target.POWERSHELL: "Sort-Object",
            },
        ),
        description="Ordena uma coleção de objetos.",
        category="Objetos e pipeline",
    ),

    "singulis": CommandInfo(
        name="singulis",
        command=CommandTarget(
            targets={
                Target.POWERSHELL: "ForEach-Object",
            },
        ),
        description="Executa uma ação para cada objeto da coleção.",
        category="Objetos e pipeline",
    ),

    "metire": CommandInfo(
        name="metire",
        command=CommandTarget(
            targets={
                Target.POWERSHELL: "Measure-Object",
            },
        ),
        description="Calcula contagem, soma, média, mínimo e máximo.",
        category="Objetos e pipeline",
    ),
}


__all__ = [
    "OBJECTS",
]