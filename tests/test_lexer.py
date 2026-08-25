import pytest

from core.parsing import Lexer, Token
from core.utils import TranslationError


@pytest.fixture
def lexer() -> Lexer:
    return Lexer()


def values(tokens: list[Token]) -> list[str]:
    return [token.value for token in tokens]


# ==========================================================
# COMANDOS
# ==========================================================


def test_lexer_simple_command(lexer):
    tokens = lexer.tokenize("ubi")

    assert values(tokens) == ["ubi"]


def test_lexer_multiple_arguments(lexer):
    tokens = lexer.tokenize(
        "loco pasta arquivo"
    )

    assert values(tokens) == [
        "loco",
        "pasta",
        "arquivo",
    ]


def test_lexer_ignores_surrounding_spaces(lexer):
    tokens = lexer.tokenize(
        "   ubi   "
    )

    assert values(tokens) == ["ubi"]


def test_lexer_multiple_spaces(lexer):
    tokens = lexer.tokenize(
        "ubi     teste"
    )

    assert values(tokens) == [
        "ubi",
        "teste",
    ]


# ==========================================================
# WINDOWS PATHS
# ==========================================================


def test_lexer_preserves_windows_path(lexer):
    tokens = lexer.tokenize(
        r"loco C:\Users\delta\Desktop"
    )

    assert values(tokens) == [
        "loco",
        r"C:\Users\delta\Desktop",
    ]


# ==========================================================
# ASPAS
# ==========================================================


def test_lexer_double_quotes(lexer):
    tokens = lexer.tokenize(
        'lege "C:\\Program Files\\teste.txt"'
    )

    assert values(tokens) == [
        "lege",
        r"C:\Program Files\teste.txt",
    ]


def test_lexer_single_quotes(lexer):
    tokens = lexer.tokenize(
        "lege 'arquivo teste.txt'"
    )

    assert values(tokens) == [
        "lege",
        "arquivo teste.txt",
    ]


def test_lexer_multiple_quoted_arguments(lexer):
    tokens = lexer.tokenize(
        'copy "arquivo 1.txt" "arquivo 2.txt"'
    )

    assert values(tokens) == [
        "copy",
        "arquivo 1.txt",
        "arquivo 2.txt",
    ]


def test_lexer_empty_quoted_argument(lexer):
    tokens = lexer.tokenize(
        'echo ""'
    )

    assert values(tokens) == [
        "echo",
        "",
    ]


def test_lexer_unclosed_double_quotes(lexer):
    with pytest.raises(TranslationError):
        lexer.tokenize(
            'lege "arquivo'
        )


def test_lexer_unclosed_single_quotes(lexer):
    with pytest.raises(TranslationError):
        lexer.tokenize(
            "lege 'arquivo"
        )


# ==========================================================
# ENTRADA
# ==========================================================


def test_lexer_empty_input(lexer):
    with pytest.raises(TranslationError):
        lexer.tokenize("")


def test_lexer_only_spaces(lexer):
    with pytest.raises(TranslationError):
        lexer.tokenize("     ")


# ==========================================================
# CARACTERES ESPECIAIS
# ==========================================================


def test_lexer_argument_with_special_characters(lexer):
    tokens = lexer.tokenize(
        "echo $USER"
    )

    assert values(tokens) == [
        "echo",
        "$USER",
    ]


def test_lexer_multiple_variables(lexer):
    tokens = lexer.tokenize(
        "echo $USER $HOME"
    )

    assert values(tokens) == [
        "echo",
        "$USER",
        "$HOME",
    ]