from core.builtins.variable_builtin import VariableBuiltin
from core.session import Context
from core.variables import VariableManager


def test_set():

    context = Context()

    builtin = VariableBuiltin(
        VariableManager(context)
    )

    builtin.set("ARB_TEST", "123")

    assert context.env["ARB_TEST"] == "123"


def test_remove():

    context = Context()

    builtin = VariableBuiltin(
        VariableManager(context)
    )

    builtin.set("ARB_TEST", "123")

    builtin.remove("ARB_TEST")

    assert "ARB_TEST" not in context.env


def test_show():

    context = Context()

    builtin = VariableBuiltin(
        VariableManager(context)
    )

    builtin.set("ARB_TEST", "123")

    result = builtin.show()

    assert "ARB_TEST" in result.stdout
    assert "123" in result.stdout