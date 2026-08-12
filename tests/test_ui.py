from unittest.mock import patch

from core.commands import CommandInfo
from ui import UI


def test_ui_help_without_command():

    commands = [
        CommandInfo(
            name="teste",
            description="Teste",
            category="Testes",
        )
    ]

    with patch.object(
        UI._help_system,
        "all",
        return_value=commands,
    ) as mock_all, patch.object(
        UI._help_renderer,
        "render_all",
    ) as mock_render_all:

        UI.help()

    mock_all.assert_called_once_with()

    mock_render_all.assert_called_once_with(
        commands,
    )


def test_ui_help_with_command():

    command = CommandInfo(
        name="teste",
        description="Teste",
        category="Testes",
    )

    with patch.object(
        UI._help_system,
        "get",
        return_value=command,
    ) as mock_get, patch.object(
        UI._help_renderer,
        "render",
    ) as mock_render:

        UI.help("teste")

    mock_get.assert_called_once_with(
        "teste",
    )

    mock_render.assert_called_once_with(
        command,
    )


def test_ui_help_does_not_render_all_when_command_is_given():

    command = CommandInfo(
        name="teste",
        description="Teste",
        category="Testes",
    )

    with patch.object(
        UI._help_system,
        "get",
        return_value=command,
    ), patch.object(
        UI._help_renderer,
        "render",
    ) as mock_render, patch.object(
        UI._help_renderer,
        "render_all",
    ) as mock_render_all:

        UI.help("teste")

    mock_render.assert_called_once_with(
        command,
    )

    mock_render_all.assert_not_called()