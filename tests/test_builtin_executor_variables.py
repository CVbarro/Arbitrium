from core.builtins import BuiltinExecutor
from core.commands import CommandInfo, ParsedCommand
from core.session import Context


def make_command(
    builtin: str,
    args: list[str],
):

    return ParsedCommand(
        info=CommandInfo(
            name=builtin,
            powershell="",
            description="",
            category="",
            builtin=builtin,
        ),
        args=args,
    )


def test_export():

    executor = BuiltinExecutor()

    context = Context()

    command = make_command(
        "export",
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
        "unset",
        ["ARB_TEST"],
    )

    executor.execute(
        command,
        context,
    )

    assert "ARB_TEST" not in context.env