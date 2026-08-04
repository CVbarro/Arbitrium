from core.builtins import BuiltinExecutor
from core.commands import (
    BuiltinName,
    CommandInfo,
    CommandTarget,
    ParsedCommand,
)
from core.session import Context


def make_command(
    builtin: BuiltinName,
    args: list[str],
) -> ParsedCommand:

    return ParsedCommand(
        info=CommandInfo(
            name=builtin.value,
            description="",
            category="",
            command=CommandTarget(),  # builtin não precisa de implementação externa
            builtin=builtin,
        ),
        args=args,
    )


def test_export():

    executor = BuiltinExecutor()
    context = Context()

    command = make_command(
        BuiltinName.EXPORT,
        ["ARB_TEST=123"],
    )

    executor.execute(
        command,
        context,
    )

    assert context.env["ARB_TEST"] == "123"


def test_unset():

    executor = BuiltinExecutor()
    context = Context()

    context.env["ARB_TEST"] = "123"

    command = make_command(
        BuiltinName.UNSET,
        ["ARB_TEST"],
    )

    executor.execute(
        command,
        context,
    )

    assert "ARB_TEST" not in context.env