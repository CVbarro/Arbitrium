from core.alias import AliasRegistry


def test_get_existing_alias():

    assert (
        AliasRegistry.get("ls")
        == "filii"
    )


def test_get_is_case_insensitive():

    assert (
        AliasRegistry.get("LS")
        == "filii"
    )


def test_get_unknown_alias_returns_none():

    assert (
        AliasRegistry.get("unknown")
        is None
    )


def test_exists_returns_true():

    assert AliasRegistry.exists("ls")


def test_exists_returns_false():

    assert not AliasRegistry.exists("unknown")


def test_all_returns_registered_aliases():

    aliases = AliasRegistry.all()

    assert aliases["ls"] == "filii"
    assert aliases["cat"] == "lege"
    assert aliases["grep"] == "quaere"


def test_all_returns_copy():

    aliases = AliasRegistry.all()

    aliases["fake"] = "fake"

    assert (
        AliasRegistry.get("fake")
        is None
    )