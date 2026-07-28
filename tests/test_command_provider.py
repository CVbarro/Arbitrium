from core.commands import CommandRegistry
from core.completion import CommandProvider


def test_complete_empty_returns_all_commands():

    provider = CommandProvider()

    result = provider.complete("")

    expected = sorted(CommandRegistry.COMMANDS.keys())

    assert result == expected


def test_complete_exact_prefix():

    provider = CommandProvider()

    result = provider.complete("le")

    assert  any(cmd.startswith("le") for cmd in result)

    assert all(command.startswith("le") for command in result)


def test_complete_is_case_insensitive():

    provider = CommandProvider()

    lower = provider.complete("le")
    upper = provider.complete("LE")

    assert lower == upper


def test_complete_unknown_prefix_returns_empty_list():

    provider = CommandProvider()

    result = provider.complete("xxxxxxxx")

    assert result == []


def test_complete_returns_sorted_commands():

    provider = CommandProvider()

    result = provider.complete("")

    assert result == sorted(result)


def test_complete_contains_no_duplicates():

    provider = CommandProvider()

    result = provider.complete("")

    assert len(result) == len(set(result))