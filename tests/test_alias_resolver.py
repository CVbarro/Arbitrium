from core.alias import AliasResolver
from core.parsing import Lexer, TokenType


def make_tokens(
    text: str,
):
    return Lexer().tokenize(text)


def test_resolve_single_alias():

    tokens = make_tokens("ls")

    result = AliasResolver.resolve(
        tokens,
    )

    assert len(result) == 1
    assert result[0].type is TokenType.WORD
    assert result[0].value == "filii"


def test_resolve_alias_with_arguments():

    tokens = make_tokens("ls src")

    result = AliasResolver.resolve(
        tokens,
    )

    assert [token.value for token in result] == [
        "filii",
        "src",
    ]


def test_resolve_is_case_insensitive():

    tokens = make_tokens("LS src")

    result = AliasResolver.resolve(
        tokens,
    )

    assert [token.value for token in result] == [
        "filii",
        "src",
    ]


def test_resolve_unknown_alias_returns_original():

    tokens = make_tokens("teste src")

    result = AliasResolver.resolve(
        tokens,
    )

    assert result == tokens


def test_resolve_empty_tokens():

    tokens = []

    result = AliasResolver.resolve(
        tokens,
    )

    assert result == []


def test_resolve_does_not_modify_original_tokens():

    tokens = make_tokens("ls src")

    original = list(tokens)

    result = AliasResolver.resolve(
        tokens,
    )

    assert tokens == original

    assert [token.value for token in result] == [
        "filii",
        "src",
    ]


def test_resolve_does_not_resolve_second_token():

    tokens = make_tokens(
        "teste ls",
    )

    result = AliasResolver.resolve(
        tokens,
    )

    assert [token.value for token in result] == [
        "teste",
        "ls",
    ]


def test_resolve_does_not_resolve_argument():

    tokens = make_tokens(
        "echo ls",
    )

    result = AliasResolver.resolve(
        tokens,
    )

    assert [token.value for token in result] == [
        "echo",
        "ls",
    ]


def test_resolve_pipeline_only_first_command():

    tokens = make_tokens(
        "ls | grep teste",
    )

    result = AliasResolver.resolve(
        tokens,
    )

    assert [token.value for token in result] == [
        "filii",
        "|",
        "grep",
        "teste",
    ]