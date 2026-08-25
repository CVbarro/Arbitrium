import pytest

from core.commands import Target
from core.parsing import Lexer, Parser
from core.utils import TranslationError, ValidationError


@pytest.fixture
def lexer() -> Lexer:
    return Lexer()


@pytest.fixture
def parser() -> Parser:
    return Parser()


def tokenize(
    lexer: Lexer,
    value: str,
):
    return lexer.tokenize(value)


# ==========================================================
# COMANDO
# ==========================================================


def test_parse_valid_command(parser, lexer):

    tokens = tokenize(
        lexer,
        "ubi",
    )

    pipeline = parser.parse(tokens)

    assert len(pipeline.commands) == 1

    command = pipeline.commands[0]

    assert (
        command.info.command.get(Target.POWERSHELL)
        == "Get-Location"
    )

    assert command.args == []
    assert command.raw == "ubi"

    assert pipeline.redirect is None


def test_parse_command_with_argument(parser, lexer):

    tokens = tokenize(
        lexer,
        "loco C:/Users",
    )

    pipeline = parser.parse(tokens)

    command = pipeline.commands[0]

    assert command.args == [
        "C:/Users",
    ]


def test_parse_multiple_arguments(parser, lexer):

    tokens = tokenize(
        lexer,
        "filii pasta1 pasta2",
    )

    pipeline = parser.parse(tokens)

    command = pipeline.commands[0]

    assert command.args == [
        "pasta1",
        "pasta2",
    ]


def test_parse_command_is_case_insensitive(parser, lexer):

    tokens = tokenize(
        lexer,
        "UBI",
    )

    pipeline = parser.parse(tokens)

    command = pipeline.commands[0]

    assert (
        command.info.command.get(Target.POWERSHELL)
        == "Get-Location"
    )


# ==========================================================
# VALIDATORS
# ==========================================================


def test_parse_runs_validator(parser, lexer):

    tokens = tokenize(
        lexer,
        "loco",
    )

    with pytest.raises(ValidationError):
        parser.parse(tokens)


def test_parse_validator_accepts_valid_argument(
    parser,
    lexer,
):

    tokens = tokenize(
        lexer,
        "loco C:/",
    )

    pipeline = parser.parse(tokens)

    assert pipeline.commands[0].args == [
        "C:/",
    ]


# ==========================================================
# ERROS
# ==========================================================


def test_parse_unknown_command(parser, lexer):

    tokens = tokenize(
        lexer,
        "qualquercoisa",
    )

    with pytest.raises(TranslationError):
        parser.parse(tokens)


# ==========================================================
# RAW
# ==========================================================


def test_parse_preserves_raw_input(parser, lexer):

    tokens = tokenize(
        lexer,
        "ubi",
    )

    pipeline = parser.parse(tokens)

    assert pipeline.commands[0].raw == "ubi"


# ==========================================================
# COMMAND INFO
# ==========================================================


def test_parse_preserves_command_info(parser, lexer):

    tokens = tokenize(
        lexer,
        "ubi",
    )

    pipeline = parser.parse(tokens)

    command = pipeline.commands[0]

    assert command.info.name == "ubi"