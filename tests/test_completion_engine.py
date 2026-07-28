from unittest.mock import Mock

from core.completion import CompletionEngine
from core.session import Context


def make_engine():

    command_provider = Mock()
    path_provider = Mock()
    variable_provider = Mock()
    history_provider = Mock()

    engine = CompletionEngine(
        command_provider=command_provider,
        path_provider=path_provider,
        variable_provider=variable_provider,
        history_provider=history_provider,
    )

    return (
        engine,
        command_provider,
        path_provider,
        variable_provider,
        history_provider,
    )


def test_empty_input_uses_command_provider():

    (
        engine,
        command_provider,
        path_provider,
        variable_provider,
        history_provider,
    ) = make_engine()

    context = Context()

    command_provider.complete.return_value = [
        "legere",
        "scribere",
    ]

    result = engine.complete(
        "",
        context,
    )

    assert result == [
        "legere",
        "scribere",
    ]

    command_provider.complete.assert_called_once_with("")
    path_provider.complete.assert_not_called()
    variable_provider.complete.assert_not_called()
    history_provider.complete.assert_not_called()


def test_command_completion_uses_history_and_commands():

    (
        engine,
        command_provider,
        path_provider,
        variable_provider,
        history_provider,
    ) = make_engine()

    context = Context()

    history_provider.complete.return_value = [
        "legere README.md",
    ]

    command_provider.complete.return_value = [
        "legere",
    ]

    result = engine.complete(
        "leg",
        context,
    )

    assert result == [
        "legere README.md",
        "legere",
    ]

    history_provider.complete.assert_called_once()
    command_provider.complete.assert_called_once()
    path_provider.complete.assert_not_called()
    variable_provider.complete.assert_not_called()


def test_variable_completion():

    (
        engine,
        command_provider,
        path_provider,
        variable_provider,
        history_provider,
    ) = make_engine()

    context = Context()

    variable_provider.complete.return_value = [
        "%PATH%",
    ]

    result = engine.complete(
        "echo %PA",
        context,
    )

    assert result == [
        "%PATH%",
    ]

    variable_provider.complete.assert_called_once_with(
        "%PA",
        context,
    )

    command_provider.complete.assert_not_called()
    history_provider.complete.assert_not_called()
    path_provider.complete.assert_not_called()


def test_path_completion():

    (
        engine,
        command_provider,
        path_provider,
        variable_provider,
        history_provider,
    ) = make_engine()

    context = Context()

    path_provider.complete.return_value = [
        "main.py",
    ]

    result = engine.complete(
        "legere ma",
        context,
    )

    assert result == [
        "main.py",
    ]

    path_provider.complete.assert_called_once_with(
        "ma",
        context,
    )

    command_provider.complete.assert_not_called()
    history_provider.complete.assert_not_called()
    variable_provider.complete.assert_not_called()


def test_duplicate_suggestions_are_removed():

    (
        engine,
        command_provider,
        path_provider,
        variable_provider,
        history_provider,
    ) = make_engine()

    context = Context()

    history_provider.complete.return_value = [
        "legere",
        "legere",
    ]

    command_provider.complete.return_value = [
        "legere",
        "scribere",
    ]

    result = engine.complete(
        "le",
        context,
    )

    assert result == [
        "legere",
        "scribere",
    ]


def test_trailing_spaces_are_ignored():

    (
        engine,
        command_provider,
        path_provider,
        variable_provider,
        history_provider,
    ) = make_engine()

    context = Context()

    path_provider.complete.return_value = [
        "main.py",
    ]

    result = engine.complete(
        "legere main   ",
        context,
    )

    assert result == [
        "main.py",
    ]

    path_provider.complete.assert_called_once_with(
        "main",
        context,
    )