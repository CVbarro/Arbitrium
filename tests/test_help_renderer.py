from __future__ import annotations

from io import StringIO

from rich.console import Console

from core.commands import (
    BuiltinName,
    CommandInfo,
    CommandTarget,
    Target,
)
from core.help import HelpRenderer

# ==========================================================
# Helpers
# ==========================================================


def make_console() -> tuple[Console, StringIO]:
    output = StringIO()

    console = Console(
        file=output,
        force_terminal=False,
        color_system=None,
    )

    return console, output


def make_command(
    name: str = "teste",
    description: str = "Comando de teste",
    category: str = "Teste",
    *,
    command: CommandTarget | None = None,
    builtin: BuiltinName | None = None,
    validator=None,
) -> CommandInfo:

    return CommandInfo(
        name=name,
        description=description,
        category=category,
        command=command,
        builtin=builtin,
        validator=validator,
    )


# ==========================================================
# render
# ==========================================================


def test_render_command():

    console, output = make_console()

    renderer = HelpRenderer(console)

    command = make_command(
        name="filii",
        description="Lista arquivos e diretórios.",
        category="Arquivos",
    )

    renderer.render(command)

    result = output.getvalue()

    assert "Help" in result
    assert "Comando" in result
    assert "filii" in result
    assert "Descrição" in result
    assert "Lista arquivos e diretórios." in result
    assert "Categoria" in result
    assert "Arquivos" in result


def test_render_command_with_targets():

    console, output = make_console()

    renderer = HelpRenderer(console)

    target = CommandTarget(
        {
            Target.POWERSHELL: "Get-ChildItem",
            Target.BASH: "ls",
            Target.CMD: "dir",
        }
    )

    command = make_command(
        name="filii",
        command=target,
    )

    renderer.render(command)

    result = output.getvalue()

    assert "Targets" in result
    assert "powershell" in result
    assert "bash" in result
    assert "cmd" in result


def test_render_command_with_builtin():

    console, output = make_console()

    renderer = HelpRenderer(console)

    command = make_command(
        name="sair",
        builtin=BuiltinName.EXIT,
    )

    renderer.render(command)

    result = output.getvalue()

    assert "Builtin" in result
    assert "exit" in result


def test_render_command_with_validator():

    console, output = make_console()

    renderer = HelpRenderer(console)

    def validator(args: list[str]) -> None:
        pass

    command = make_command(
        name="loco",
        validator=validator,
    )

    renderer.render(command)

    result = output.getvalue()

    assert "Validação" in result
    assert "Possui validação de argumentos" in result


# ==========================================================
# render_all
# ==========================================================


def test_render_all():

    console, output = make_console()

    renderer = HelpRenderer(console)

    commands = [
        make_command(
            name="loco",
            description="Muda o diretório.",
            category="Navegação",
        ),
        make_command(
            name="filii",
            description="Lista arquivos.",
            category="Arquivos",
        ),
        make_command(
            name="ubi",
            description="Mostra o diretório atual.",
            category="Navegação",
        ),
    ]

    renderer.render_all(commands)

    result = output.getvalue()

    assert "Help" in result
    assert "Comandos disponíveis" in result

    assert "Arquivos" in result
    assert "Navegação" in result

    assert "filii" in result
    assert "loco" in result
    assert "ubi" in result


def test_render_all_sorts_categories():

    console, output = make_console()

    renderer = HelpRenderer(console)

    commands = [
        make_command(
            name="cmd2",
            category="Zeta",
        ),
        make_command(
            name="cmd1",
            category="Arquivos",
        ),
    ]

    renderer.render_all(commands)

    result = output.getvalue()

    assert result.index("Arquivos") < result.index("Zeta")


# ==========================================================
# render_category
# ==========================================================


def test_render_category():

    console, output = make_console()

    renderer = HelpRenderer(console)

    commands = [
        make_command(
            name="filii",
            description="Lista arquivos.",
            category="Arquivos",
        ),
        make_command(
            name="loco",
            description="Muda o diretório.",
            category="Arquivos",
        ),
    ]

    renderer.render_category(
        "Arquivos",
        commands,
    )

    result = output.getvalue()

    assert "Arquivos" in result
    assert "filii" in result
    assert "Lista arquivos." in result
    assert "loco" in result
    assert "Muda o diretório." in result


def test_render_category_sorts_commands():

    console, output = make_console()

    renderer = HelpRenderer(console)

    commands = [
        make_command(name="zeta"),
        make_command(name="alpha"),
        make_command(name="beta"),
    ]

    renderer.render_category(
        "Teste",
        commands,
    )

    result = output.getvalue()

    assert result.index("alpha") < result.index("beta")
    assert result.index("beta") < result.index("zeta")


# ==========================================================
# render_search
# ==========================================================


def test_render_search_with_results():

    console, output = make_console()

    renderer = HelpRenderer(console)

    commands = [
        make_command(
            name="filii",
            description="Lista arquivos.",
            category="Arquivos",
        ),
        make_command(
            name="loco",
            description="Muda o diretório.",
            category="Navegação",
        ),
    ]

    renderer.render_search(
        "fi",
        commands,
    )

    result = output.getvalue()

    assert "Resultados para 'fi'" in result
    assert "filii" in result
    assert "Lista arquivos." in result
    assert "Arquivos" in result


def test_render_search_without_results():

    console, output = make_console()

    renderer = HelpRenderer(console)

    renderer.render_search(
        "inexistente",
        [],
    )

    result = output.getvalue()

    assert "Nenhum comando encontrado" in result
    assert "inexistente" in result
    assert "Help" in result


def test_render_search_sorts_commands():

    console, output = make_console()

    renderer = HelpRenderer(console)

    commands = [
        make_command(name="zeta"),
        make_command(name="alpha"),
        make_command(name="beta"),
    ]

    renderer.render_search(
        "a",
        commands,
    )

    result = output.getvalue()

    assert result.index("alpha") < result.index("beta")
    assert result.index("beta") < result.index("zeta")


# ==========================================================
# render_categories
# ==========================================================


def test_render_categories():

    console, output = make_console()

    renderer = HelpRenderer(console)

    categories = [
        "Arquivos",
        "Navegação",
        "Sistema",
    ]

    renderer.render_categories(categories)

    result = output.getvalue()

    assert "Categorias" in result
    assert "Arquivos" in result
    assert "Navegação" in result
    assert "Sistema" in result


def test_render_categories_sorts_categories():

    console, output = make_console()

    renderer = HelpRenderer(console)

    renderer.render_categories(
        [
            "Zeta",
            "Arquivos",
            "Navegação",
        ]
    )

    result = output.getvalue()

    assert result.index("Arquivos") < result.index("Navegação")
    assert result.index("Navegação") < result.index("Zeta")


def test_render_categories_without_categories():

    console, output = make_console()

    renderer = HelpRenderer(console)

    renderer.render_categories([])

    result = output.getvalue()

    assert "Nenhuma categoria disponível." in result
    assert "Help" in result


# ==========================================================
# Helpers internos
# ==========================================================


def test_group_by_category():

    commands = [
        make_command(
            name="filii",
            category="Arquivos",
        ),
        make_command(
            name="loco",
            category="Navegação",
        ),
        make_command(
            name="ubi",
            category="Navegação",
        ),
    ]

    result = HelpRenderer._group_by_category(
        commands,
    )

    assert set(result.keys()) == {
        "Arquivos",
        "Navegação",
    }

    assert len(result["Arquivos"]) == 1
    assert len(result["Navegação"]) == 2


def test_group_by_category_empty():

    result = HelpRenderer._group_by_category([])

    assert result == {}