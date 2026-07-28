from core.completion import VariableProvider
from core.session import Context


def test_complete_empty_prefix_returns_all_variables():

    provider = VariableProvider()

    context = Context()

    context.env = {
        "PATH": "",
        "HOME": "",
        "USER": "",
    }

    result = provider.complete(
        "%",
        context,
    )

    assert "%PATH%" in result
    assert "%HOME%" in result
    assert "%USER%" in result


def test_complete_filters_by_prefix():

    provider = VariableProvider()

    context = Context()

    context.env = {
        "PATH": "",
        "PATHEXT": "",
        "HOME": "",
    }

    result = provider.complete(
        "%PAT",
        context,
    )

    assert "%PATH%" in result
    assert "%PATHEXT%" in result
    assert "%HOME%" not in result


def test_complete_is_case_insensitive():

    provider = VariableProvider()

    context = Context()

    context.env = {
        "PATH": "",
    }

    lower = provider.complete(
        "%pat",
        context,
    )

    upper = provider.complete(
        "%PAT",
        context,
    )

    assert lower == upper


def test_complete_unknown_variable_returns_empty_list():

    provider = VariableProvider()

    context = Context()

    context.env = {
        "PATH": "",
    }

    result = provider.complete(
        "%XYZ",
        context,
    )

    assert result == []


def test_complete_returns_sorted_variables():

    provider = VariableProvider()

    context = Context()

    context.env = {
        "ZZZ": "",
        "AAA": "",
        "BBB": "",
    }

    result = provider.complete(
        "%",
        context,
    )

    assert result == sorted(result)


def test_complete_wraps_names_with_percent_signs():

    provider = VariableProvider()

    context = Context()

    context.env = {
        "PATH": "",
    }

    result = provider.complete(
        "%",
        context,
    )

    assert result == [
        "%PATH%",
    ]