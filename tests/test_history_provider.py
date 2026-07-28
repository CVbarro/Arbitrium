from core.completion import HistoryProvider
from core.session import Context


def test_complete_empty_history_returns_empty_list():

    provider = HistoryProvider()

    context = Context()

    result = provider.complete(
        "",
        context,
    )

    assert result == []


def test_complete_returns_matching_entries():

    provider = HistoryProvider()

    context = Context()

    context.history.extend(
        [
            "legere README.md",
            "legere pyproject.toml",
            "scribere main.py",
        ]
    )

    result = provider.complete(
        "leg",
        context,
    )

    assert "legere README.md" in result
    assert "legere pyproject.toml" in result
    assert "scribere main.py" not in result


def test_complete_is_case_insensitive():

    provider = HistoryProvider()

    context = Context()

    context.history.extend(
        [
            "Legere README.md",
        ]
    )

    lower = provider.complete(
        "leg",
        context,
    )

    upper = provider.complete(
        "LEG",
        context,
    )

    assert lower == upper


def test_complete_returns_unique_entries():

    provider = HistoryProvider()

    context = Context()

    context.history.extend(
        [
            "legere README.md",
            "legere README.md",
            "legere README.md",
        ]
    )

    result = provider.complete(
        "leg",
        context,
    )

    assert result == [
        "legere README.md",
    ]


def test_complete_returns_empty_when_no_match():

    provider = HistoryProvider()

    context = Context()

    context.history.extend(
        [
            "legere README.md",
        ]
    )

    result = provider.complete(
        "xyz",
        context,
    )

    assert result == []


def test_complete_preserves_recent_history_order():

    provider = HistoryProvider()

    context = Context()

    context.history.extend(
        [
            "legere antigo.txt",
            "legere atual.txt",
        ]
    )

    result = provider.complete(
        "leg",
        context,
    )

    assert result == [
        "legere atual.txt",
        "legere antigo.txt",
    ]