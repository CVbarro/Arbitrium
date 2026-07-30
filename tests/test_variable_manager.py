from core.session import Context
from core.variables import VariableManager


def test_set_variable():

    context = Context()

    manager = VariableManager(context)

    manager.set("ARB_TEST", "123")

    assert context.env["ARB_TEST"] == "123"


def test_get_variable():

    context = Context()

    manager = VariableManager(context)

    manager.set("ARB_TEST", "123")

    assert manager.get("ARB_TEST") == "123"


def test_exists():

    context = Context()

    manager = VariableManager(context)

    manager.set("ARB_TEST", "123")

    assert manager.exists("ARB_TEST")


def test_remove():

    context = Context()

    manager = VariableManager(context)

    manager.set("ARB_TEST", "123")

    manager.remove("ARB_TEST")

    assert not manager.exists("ARB_TEST")


def test_clear():

    context = Context()

    manager = VariableManager(context)

    manager.set("ARB_A", "1")
    manager.set("ARB_B", "2")

    manager.clear()

    assert manager.all() == {}