from core.alias import AliasResolver


def test_resolve_single_alias():

    assert AliasResolver.resolve(
        "ls"
    ) == "filii"


def test_resolve_alias_with_arguments():

    assert AliasResolver.resolve(
        "ls src"
    ) == "filii src"


def test_resolve_is_case_insensitive():

    assert AliasResolver.resolve(
        "LS src"
    ) == "filii src"


def test_resolve_unknown_alias_returns_original():

    assert AliasResolver.resolve(
        "teste src"
    ) == "teste src"


def test_resolve_empty_string():

    assert AliasResolver.resolve("") == ""


def test_resolve_only_spaces():

    assert AliasResolver.resolve("   ") == ""