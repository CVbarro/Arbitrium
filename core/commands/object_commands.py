from .command_info import CommandInfo

# ==========================================================
# Objetos e Pipeline
# ==========================================================

OBJECTS: dict[str, CommandInfo] = {

    "ubires": CommandInfo(
        name="ubires",
        powershell="Where-Object",
        description="Filtra objetos de uma coleção com base em uma condição.",
        category="Objetos e pipeline",
    ),

    "elige": CommandInfo(
        name="elige",
        powershell="Select-Object",
        description="Seleciona propriedades específicas de um objeto.",
        category="Objetos e pipeline",
    ),

    "ordina": CommandInfo(
        name="ordina",
        powershell="Sort-Object",
        description="Ordena uma coleção de objetos.",
        category="Objetos e pipeline",
    ),

    "singulis": CommandInfo(
        name="singulis",
        powershell="ForEach-Object",
        description="Executa uma ação para cada objeto da coleção.",
        category="Objetos e pipeline",
    ),

    "metire": CommandInfo(
        name="metire",
        powershell="Measure-Object",
        description="Calcula contagem, soma, média, mínimo e máximo.",
        category="Objetos e pipeline",
    ),
}


__all__ = [
    "OBJECTS",
]