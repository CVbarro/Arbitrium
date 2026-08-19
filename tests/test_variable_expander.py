from core.expansion import VariableExpander
from core.session import Context


def make_context(
    **variables: str,
) -> Context:

    context = Context()

    context.env.update(
        variables,
    )

    return context


def make_expander() -> VariableExpander:

    return VariableExpander()


# ==========================================================
# SIMPLE VARIABLES
# ==========================================================


def test_expand_simple_variable():

    context = make_context(
        USER="Cesar",
    )

    expander = make_expander()

    assert (
        expander.expand(
            "$USER",
            context,
        )
        == "Cesar"
    )


def test_expand_braced_variable():

    context = make_context(
        USER="Cesar",
    )

    expander = make_expander()

    assert (
        expander.expand(
            "${USER}",
            context,
        )
        == "Cesar"
    )


def test_expand_multiple_variables():

    context = make_context(
        USER="Cesar",
        HOME="C:/Users/Cesar",
    )

    expander = make_expander()

    assert (
        expander.expand(
            "$USER -> $HOME",
            context,
        )
        == "Cesar -> C:/Users/Cesar"
    )


def test_expand_variable_inside_text():

    context = make_context(
        USER="Cesar",
    )

    expander = make_expander()

    assert (
        expander.expand(
            "Olá $USER!",
            context,
        )
        == "Olá Cesar!"
    )


# ==========================================================
# MISSING VARIABLES
# ==========================================================


def test_expand_missing_variable_to_empty_string():

    context = make_context()

    expander = make_expander()

    assert (
        expander.expand(
            "$NAO_EXISTE",
            context,
        )
        == ""
    )


def test_expand_missing_braced_variable_to_empty_string():

    context = make_context()

    expander = make_expander()

    assert (
        expander.expand(
            "${NAO_EXISTE}",
            context,
        )
        == ""
    )


# ==========================================================
# WITHOUT VARIABLES
# ==========================================================


def test_expand_without_variables():

    context = make_context()

    expander = make_expander()

    value = "echo hello world"

    assert (
        expander.expand(
            value,
            context,
        )
        == value
    )


def test_expand_empty_argument():

    context = make_context()

    expander = make_expander()

    assert (
        expander.expand(
            "",
            context,
        )
        == ""
    )


# ==========================================================
# VARIABLE NAMES
# ==========================================================


def test_expand_variable_with_numbers():

    context = make_context(
        VAR1="123",
    )

    expander = make_expander()

    assert (
        expander.expand(
            "$VAR1",
            context,
        )
        == "123"
    )


def test_expand_variable_with_underscore():

    context = make_context(
        USER_NAME="Cesar",
    )

    expander = make_expander()

    assert (
        expander.expand(
            "$USER_NAME",
            context,
        )
        == "Cesar"
    )


def test_invalid_variable_name_is_partially_expanded():

    context = make_context(
        USER="Cesar",
    )

    expander = make_expander()

    value = "$USER-NAME"

    assert (
        expander.expand(
            value,
            context,
        )
        == "Cesar-NAME"
    )


# ==========================================================
# DOLLAR
# ==========================================================


def test_dollar_without_variable_is_preserved():

    context = make_context()

    expander = make_expander()

    value = "100$"

    assert (
        expander.expand(
            value,
            context,
        )
        == value
    )


# ==========================================================
# MULTIPLE OCCURRENCES
# ==========================================================


def test_multiple_occurrences_of_same_variable():

    context = make_context(
        USER="Cesar",
    )

    expander = make_expander()

    assert (
        expander.expand(
            "$USER $USER $USER",
            context,
        )
        == "Cesar Cesar Cesar"
    )


def test_multiple_occurrences_inside_text():

    context = make_context(
        USER="Cesar",
    )

    expander = make_expander()

    assert (
        expander.expand(
            "Olá $USER, usuário $USER.",
            context,
        )
        == "Olá Cesar, usuário Cesar."
    )


# ==========================================================
# MIXED VARIABLES
# ==========================================================


def test_expand_mixed_variable_syntax():

    context = make_context(
        USER="Cesar",
        HOME="C:/Users/Cesar",
    )

    expander = make_expander()

    assert (
        expander.expand(
            "$USER -> ${HOME}",
            context,
        )
        == "Cesar -> C:/Users/Cesar"
    )


def test_expand_adjacent_variables():

    context = make_context(
        FIRST="Cesar",
        LAST="Barros",
    )

    expander = make_expander()

    assert (
        expander.expand(
            "$FIRST$LAST",
            context,
        )
        == "CesarBarros"
    )