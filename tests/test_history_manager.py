from core.history import HistoryManager
from core.session import Context


def test_record_adds_command_to_context():

    context = Context()

    history = HistoryManager(context)

    history.record("lege arquivo.txt")

    assert context.history == [
        "lege arquivo.txt",
    ]


def test_record_adds_command_to_prompt_history():

    context = Context()

    history = HistoryManager(context)

    history.record("lege arquivo.txt")

    assert list(history.prompt_history.get_strings()) == [
        "lege arquivo.txt",
    ]


def test_record_ignores_empty_command():

    context = Context()

    history = HistoryManager(context)

    history.record("")

    assert context.history == []

    assert list(history.prompt_history.get_strings()) == []


def test_record_ignores_blank_command():

    context = Context()

    history = HistoryManager(context)

    history.record("     ")

    assert context.history == []

    assert list(history.prompt_history.get_strings()) == []


def test_history_is_loaded_from_context():

    context = Context(
        history=[
            "lege a.txt",
            "quaere abc",
        ]
    )

    history = HistoryManager(context)

    assert list(history.prompt_history.get_strings()) == [
        "lege a.txt",
        "quaere abc",
    ]


def test_multiple_records_preserve_order():

    context = Context()

    history = HistoryManager(context)

    history.record("primeiro")
    history.record("segundo")
    history.record("terceiro")

    assert context.history == [
        "primeiro",
        "segundo",
        "terceiro",
    ]

    assert list(history.prompt_history.get_strings()) == [
        "primeiro",
        "segundo",
        "terceiro",
    ]