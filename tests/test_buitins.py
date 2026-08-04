import os

import pytest

from core import (
    BuiltinExecutor,
    CommandRegistry,
    Context,
    ParsedCommand,
)

# ------------------------------------------------------------------
# Navegação
# ------------------------------------------------------------------

def test_builtin_pwd(context, builtin_executor):

    result = builtin_executor.execute(
        ParsedCommand(
            info=CommandRegistry.get("ubi"),
            args=[],
            raw="ubi",
        ),
        context,
    )

    assert result.stdout == str(context.cwd)


def test_builtin_cd(tmp_path, context, builtin_executor):

    command = ParsedCommand(
        info=CommandRegistry.get("loco"),
        args=[str(tmp_path)],
        raw=f"loco {tmp_path}",
    )

    builtin_executor.execute(
        command,
        context,
    )

    assert context.cwd == tmp_path.resolve()


# ------------------------------------------------------------------
# Ambiente
# ------------------------------------------------------------------

def test_builtin_export(
    context,
    builtin_executor,
):

    command = ParsedCommand(
        info=CommandRegistry.get("ponevar"),
        args=["ARB_TEST=123"],
        raw="ponevar ARB_TEST=123",
    )

    builtin_executor.execute(
        command,
        context,
    )

    assert context.env["ARB_TEST"] == "123"


def test_builtin_unset(
    context,
    builtin_executor,
):

    context.env["ARB_TEST"] = "123"

    command = ParsedCommand(
        info=CommandRegistry.get("removevar"),
        args=["ARB_TEST"],
        raw="removevar ARB_TEST",
    )

    builtin_executor.execute(
        command,
        context,
    )

    assert "ARB_TEST" not in context.env


# ------------------------------------------------------------------
# Histórico
# ------------------------------------------------------------------

def test_builtin_history(
    context,
    builtin_executor,
):

    context.record("ubi")
    context.record("filii")

    result = builtin_executor.execute(
        ParsedCommand(
            info=CommandRegistry.get("historia"),
            args=[],
            raw="historia",
        ),
        context,
    )

    assert "ubi" in result.stdout
    assert "filii" in result.stdout


# ------------------------------------------------------------------
# Shell
# ------------------------------------------------------------------

def test_builtin_exit(
    context,
    builtin_executor,
):

    command = ParsedCommand(
        info=CommandRegistry.get("exi"),
        args=[],
        raw="exi",
    )

    with pytest.raises(SystemExit):
        builtin_executor.execute(
            command,
            context,
        )


def test_builtin_clear(monkeypatch):

    called = False

    def fake_system(command: str) -> int:
        nonlocal called

        called = True

        assert command == "cls"

        return 0

    monkeypatch.setattr(
        os,
        "system",
        fake_system,
    )

    executor = BuiltinExecutor()

    context = Context()

    command = ParsedCommand(
        info=CommandRegistry.get("purga"),
        args=[],
        raw="purga",
    )

    result = executor.execute(
        command,
        context,
    )

    assert called
    assert result.stdout == ""
    assert result.stderr == ""
    assert result.returncode == 0