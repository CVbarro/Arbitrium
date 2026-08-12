import pytest

from core.commands import CommandRegistry, Target
from core.help import HelpSystem
from core.utils import TranslationError

# ==========================================================
# GET
# ==========================================================


def test_get_existing_command():

    command = HelpSystem.get("filii")

    assert command.name == "filii"


def test_get_is_case_insensitive():

    command = HelpSystem.get("FILII")

    assert command.name == "filii"


def test_get_strips_whitespace():

    command = HelpSystem.get("  filii  ")

    assert command.name == "filii"


def test_get_empty_command():

    with pytest.raises(
        TranslationError,
        match="O comando não pode ser vazio.",
    ):
        HelpSystem.get("")


def test_get_whitespace_command():

    with pytest.raises(
        TranslationError,
        match="O comando não pode ser vazio.",
    ):
        HelpSystem.get("   ")


def test_get_unknown_command():

    with pytest.raises(
        TranslationError,
        match="Comando 'comando_inexistente' não encontrado.",
    ):
        HelpSystem.get("comando_inexistente")


# ==========================================================
# ALL
# ==========================================================


def test_all_returns_all_registered_commands():

    commands = HelpSystem.all()

    assert len(commands) == len(
        CommandRegistry.COMMANDS
    )


def test_all_returns_command_info():

    commands = HelpSystem.all()

    assert commands

    assert all(
        command.name
        for command in commands
    )


def test_all_is_sorted_by_name():

    commands = HelpSystem.all()

    names = [
        command.name
        for command in commands
    ]

    assert names == sorted(
        names,
        key=str.lower,
    )


# ==========================================================
# CATEGORY
# ==========================================================


def test_category_returns_matching_commands():

    commands = HelpSystem.category(
        "Navegação e arquivos",
    )

    assert commands

    assert all(
        command.category.lower()
        == "navegação e arquivos"
        for command in commands
    )


def test_category_is_case_insensitive():

    commands = HelpSystem.category(
        "NAVEGAÇÃO E ARQUIVOS",
    )

    assert commands

    assert all(
        command.category.lower()
        == "navegação e arquivos"
        for command in commands
    )


def test_category_strips_whitespace():

    commands = HelpSystem.category(
        "  Navegação e arquivos  ",
    )

    assert commands


def test_category_unknown_returns_empty_list():

    commands = HelpSystem.category(
        "categoria_inexistente",
    )

    assert commands == []


def test_category_empty_returns_empty_list():

    assert HelpSystem.category("") == []


def test_category_whitespace_returns_empty_list():

    assert HelpSystem.category("   ") == []


def test_category_is_sorted_by_name():

    commands = HelpSystem.category(
        "Navegação e arquivos",
    )

    names = [
        command.name
        for command in commands
    ]

    assert names == sorted(
        names,
        key=str.lower,
    )


# ==========================================================
# CATEGORIES
# ==========================================================


def test_categories_returns_available_categories():

    categories = HelpSystem.categories()

    assert categories


def test_categories_contains_registered_categories():

    categories = HelpSystem.categories()

    expected = {
        command.category
        for command in CommandRegistry.COMMANDS.values()
    }

    assert set(categories) == expected


def test_categories_is_sorted():

    categories = HelpSystem.categories()

    assert categories == sorted(
        categories,
        key=str.lower,
    )


# ==========================================================
# SEARCH
# ==========================================================


def test_search_by_command_name():

    results = HelpSystem.search("filii")

    assert results

    assert any(
        command.name == "filii"
        for command in results
    )


def test_search_is_case_insensitive():

    results = HelpSystem.search("FILII")

    assert results

    assert any(
        command.name == "filii"
        for command in results
    )


def test_search_by_partial_name():

    results = HelpSystem.search("fil")

    assert results

    assert any(
        "fil" in command.name.lower()
        for command in results
    )


def test_search_by_description():

    results = HelpSystem.search("diretório")

    assert results

    assert any(
        "diretório" in command.description.lower()
        for command in results
    )


def test_search_unknown_query():

    results = HelpSystem.search(
        "xyz_comando_inexistente",
    )

    assert results == []


def test_search_empty_query():

    assert HelpSystem.search("") == []


def test_search_whitespace_query():

    assert HelpSystem.search("   ") == []


def test_search_is_sorted_by_name():

    results = HelpSystem.search("a")

    names = [
        command.name
        for command in results
    ]

    assert names == sorted(
        names,
        key=str.lower,
    )


# ==========================================================
# EXISTS
# ==========================================================


def test_exists_existing_command():

    assert HelpSystem.exists("filii")


def test_exists_is_case_insensitive():

    assert HelpSystem.exists("FILII")


def test_exists_strips_whitespace():

    assert HelpSystem.exists("  filii  ")


def test_exists_unknown_command():

    assert not HelpSystem.exists(
        "comando_inexistente",
    )


def test_exists_empty_command():

    assert not HelpSystem.exists("")


def test_exists_whitespace_command():

    assert not HelpSystem.exists("   ")


# ==========================================================
# BUILTINS
# ==========================================================


def test_builtins_returns_only_builtins():

    commands = HelpSystem.builtins()

    assert commands

    assert all(
        command.builtin is not None
        for command in commands
    )


def test_builtins_are_registered_commands():

    commands = HelpSystem.builtins()

    registered = CommandRegistry.COMMANDS

    assert all(
        command.name in registered
        for command in commands
    )


def test_builtins_are_sorted():

    commands = HelpSystem.builtins()

    names = [
        command.name
        for command in commands
    ]

    assert names == sorted(
        names,
        key=str.lower,
    )


# ==========================================================
# TARGET
# ==========================================================


def test_for_target_returns_supported_commands():

    commands = HelpSystem.for_target(
        Target.POWERSHELL,
    )

    assert commands

    assert all(
        command.command is not None
        and command.command.supports(
            Target.POWERSHELL,
        )
        for command in commands
    )


def test_for_target_excludes_unsupported_commands():

    commands = HelpSystem.for_target(
        Target.POWERSHELL,
    )

    assert all(
        command.command is not None
        and command.command.supports(
            Target.POWERSHELL,
        )
        for command in commands
    )


def test_for_target_is_sorted():

    commands = HelpSystem.for_target(
        Target.POWERSHELL,
    )

    names = [
        command.name
        for command in commands
    ]

    assert names == sorted(
        names,
        key=str.lower,
    )


def test_for_target_bash():

    commands = HelpSystem.for_target(
        Target.BASH,
    )

    assert all(
        command.command is not None
        and command.command.supports(
            Target.BASH,
        )
        for command in commands
    )


def test_for_target_cmd():

    commands = HelpSystem.for_target(
        Target.CMD,
    )

    assert all(
        command.command is not None
        and command.command.supports(
            Target.CMD,
        )
        for command in commands
    )