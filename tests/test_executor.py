from __future__ import annotations

import subprocess
from pathlib import Path
from unittest.mock import patch

import pytest

from core import Context
from core.commands import (
    BuiltinName,
    CommandInfo,
    CommandTarget,
    ParsedCommand,
    ParsedPipeline,
    Redirect,
    Target,
)
from core.execution_result import ExecutionResult
from core.executor import Executor
from core.utils import ExecutionError

# ==========================================================
# Helpers
# ==========================================================


def make_command(
    executable: str = "Get-Process",
    args: list[str] | None = None,
    *,
    builtin: BuiltinName | None = None,
) -> ParsedCommand:

    target = CommandTarget(
        {
            Target.POWERSHELL: executable,
        }
    )

    return ParsedCommand(
        info=CommandInfo(
            name="teste",
            description="Teste",
            category="Teste",
            command=target,
            builtin=builtin,
        ),
        args=args or [],
        raw="teste",
    )


def make_pipeline(
    *commands: ParsedCommand,
    redirect: Redirect | None = None,
) -> ParsedPipeline:

    return ParsedPipeline(
        commands=list(commands),
        redirect=redirect,
    )


# ==========================================================
# _build_command
# ==========================================================


def test_build_command_without_arguments():

    command = make_command()

    result = Executor._build_command(
        command,
        Target.POWERSHELL,
    )

    assert result == "Get-Process"


def test_build_command_with_arguments():

    command = make_command(
        "Get-Content",
        ["arquivo.txt"],
    )

    result = Executor._build_command(
        command,
        Target.POWERSHELL,
    )

    assert result == "Get-Content arquivo.txt"


def test_build_command_many_arguments():

    command = make_command(
        "Copy-Item",
        [
            "origem.txt",
            "destino.txt",
        ],
    )

    result = Executor._build_command(
        command,
        Target.POWERSHELL,
    )

    assert result == (
        "Copy-Item origem.txt destino.txt"
    )


def test_build_command_missing_target():

    command = ParsedCommand(
        info=CommandInfo(
            name="teste",
            description="",
            category="",
        ),
        args=[],
    )

    with pytest.raises(
        ExecutionError,
        match="não possui implementação",
    ):
        Executor._build_command(
            command,
            Target.POWERSHELL,
        )


def test_build_command_target_not_supported():

    target = CommandTarget(
        {
            Target.BASH: "pwd",
        }
    )

    command = ParsedCommand(
        info=CommandInfo(
            name="teste",
            description="",
            category="",
            command=target,
        ),
        args=[],
    )

    with pytest.raises(
        ExecutionError,
        match="não possui implementação",
    ):
        Executor._build_command(
            command,
            Target.POWERSHELL,
        )


# ==========================================================
# _build_pipeline
# ==========================================================


def test_build_pipeline_single_command():

    pipeline = make_pipeline(
        make_command(),
    )

    result = Executor._build_pipeline(
        pipeline,
        Target.POWERSHELL,
    )

    assert result == "Get-Process"


def test_build_pipeline_two_commands():

    pipeline = make_pipeline(
        make_command(
            "Get-Content",
            ["teste.txt"],
        ),
        make_command(
            "Select-String",
            ["erro"],
        ),
    )

    result = Executor._build_pipeline(
        pipeline,
        Target.POWERSHELL,
    )

    assert (
        result
        == "Get-Content teste.txt | Select-String erro"
    )


def test_build_pipeline_three_commands():

    pipeline = make_pipeline(
        make_command("A"),
        make_command("B"),
        make_command("C"),
    )

    result = Executor._build_pipeline(
        pipeline,
        Target.POWERSHELL,
    )

    assert result == "A | B | C"


@pytest.mark.parametrize(
    ("operator", "target"),
    [
        (">", "saida.txt"),
        (">>", "saida.txt"),
        ("2>", "erro.txt"),
        ("2>>", "erro.txt"),
    ],
)
def test_build_pipeline_redirects(
    operator,
    target,
):

    pipeline = make_pipeline(
        make_command(
            "Get-Content",
            ["teste.txt"],
        ),
        redirect=Redirect(
            operator,
            target,
        ),
    )

    result = Executor._build_pipeline(
        pipeline,
        Target.POWERSHELL,
    )

    assert (
        result
        == f"Get-Content teste.txt {operator} {target}"
    )


def test_build_pipeline_with_pipe_and_redirect():

    pipeline = make_pipeline(
        make_command(
            "Get-Content",
            ["teste.txt"],
        ),
        make_command(
            "Select-String",
            ["erro"],
        ),
        redirect=Redirect(
            ">",
            "saida.txt",
        ),
    )

    result = Executor._build_pipeline(
        pipeline,
        Target.POWERSHELL,
    )

    assert (
        result
        == "Get-Content teste.txt | Select-String erro > saida.txt"
    )



    # ==========================================================
# execute()
# ==========================================================


@patch("core.executor.subprocess.run")
def test_execute_success(mock_run):

    mock_run.return_value = subprocess.CompletedProcess(
        args=[],
        returncode=0,
        stdout="ok",
        stderr="",
    )

    executor = Executor()
    context = Context()

    result = executor.execute(
        make_pipeline(
            make_command(),
        ),
        context,
    )

    assert isinstance(
        result,
        ExecutionResult,
    )

    assert result.stdout == "ok"
    assert result.stderr == ""
    assert result.returncode == 0

    assert context.last_exit_code == 0


@patch("core.executor.subprocess.run")
def test_execute_calls_subprocess(mock_run):

    mock_run.return_value = subprocess.CompletedProcess(
        args=[],
        returncode=0,
        stdout="",
        stderr="",
    )

    executor = Executor()
    context = Context()

    executor.execute(
        make_pipeline(
            make_command(),
        ),
        context,
    )

    mock_run.assert_called_once_with(
        [
            "powershell",
            "-Command",
            "Get-Process",
        ],
        cwd=context.cwd,
        env=context.env,
        text=True,
        capture_output=True,
        check=False,
    )


@patch("core.executor.subprocess.run")
def test_execute_pipeline(mock_run):

    mock_run.return_value = subprocess.CompletedProcess(
        args=[],
        returncode=0,
        stdout="",
        stderr="",
    )

    executor = Executor()

    context = Context()

    executor.execute(
        make_pipeline(
            make_command(
                "Get-Content",
                ["teste.txt"],
            ),
            make_command(
                "Select-String",
                ["erro"],
            ),
        ),
        context,
    )

    mock_run.assert_called_once_with(
        [
            "powershell",
            "-Command",
            "Get-Content teste.txt | Select-String erro",
        ],
        cwd=context.cwd,
        env=context.env,
        text=True,
        capture_output=True,
        check=False,
    )


@patch("core.executor.subprocess.run")
def test_execute_pipeline_with_redirect(mock_run):

    mock_run.return_value = subprocess.CompletedProcess(
        args=[],
        returncode=0,
        stdout="",
        stderr="",
    )

    executor = Executor()

    context = Context()

    executor.execute(
        make_pipeline(
            make_command(
                "Get-Content",
                ["teste.txt"],
            ),
            make_command(
                "Select-String",
                ["erro"],
            ),
            redirect=Redirect(
                ">",
                "saida.txt",
            ),
        ),
        context,
    )

    mock_run.assert_called_once_with(
        [
            "powershell",
            "-Command",
            "Get-Content teste.txt | Select-String erro > saida.txt",
        ],
        cwd=context.cwd,
        env=context.env,
        text=True,
        capture_output=True,
        check=False,
    )


@patch("core.executor.subprocess.run")
def test_execute_uses_context_cwd(mock_run):

    mock_run.return_value = subprocess.CompletedProcess(
        args=[],
        returncode=0,
        stdout="",
        stderr="",
    )

    context = Context()
    context.cwd = Path("C:/Windows")

    Executor().execute(
        make_pipeline(
            make_command(),
        ),
        context,
    )

    mock_run.assert_called_once_with(
        [
            "powershell",
            "-Command",
            "Get-Process",
        ],
        cwd=Path("C:/Windows"),
        env=context.env,
        text=True,
        capture_output=True,
        check=False,
    )


# ==========================================================
# Builtins
# ==========================================================


@patch("core.executor.BuiltinExecutor.execute")
def test_execute_calls_builtin(mock_builtin):

    mock_builtin.return_value = ExecutionResult()

    executor = Executor()

    context = Context()

    executor.execute(
        make_pipeline(
            make_command(
                "Set-Location",
                args=["C:/"],
                builtin=BuiltinName.CD,
            ),
        ),
        context,
    )

    mock_builtin.assert_called_once()


@patch("core.executor.BuiltinExecutor.execute")
def test_execute_builtin_returns_result(mock_builtin):

    expected = ExecutionResult(
        stdout="ok",
        stderr="",
        returncode=0,
    )

    mock_builtin.return_value = expected

    executor = Executor()

    context = Context()

    result = executor.execute(
        make_pipeline(
            make_command(
                builtin=BuiltinName.PWD,
            ),
        ),
        context,
    )

    assert result is expected

    assert context.last_exit_code == 0


@patch("core.executor.BuiltinExecutor.execute")
@patch("core.executor.subprocess.run")
def test_builtin_does_not_call_subprocess(
    mock_run,
    mock_builtin,
):

    mock_builtin.return_value = ExecutionResult()

    executor = Executor()

    context = Context()

    executor.execute(
        make_pipeline(
            make_command(
                builtin=BuiltinName.PWD,
            ),
        ),
        context,
    )

    mock_builtin.assert_called_once()

    mock_run.assert_not_called()

    # ==========================================================
# Errors
# ==========================================================


@patch("core.executor.subprocess.run")
def test_execute_raises_os_error(mock_run):

    mock_run.side_effect = OSError(
        "PowerShell não encontrado",
    )

    executor = Executor()
    context = Context()

    with pytest.raises(
        ExecutionError,
        match="PowerShell não encontrado",
    ):
        executor.execute(
            make_pipeline(
                make_command(),
            ),
            context,
        )

    assert context.last_exit_code == -1


@patch("core.executor.subprocess.run")
def test_execute_raises_execution_error(mock_run):

    mock_run.return_value = subprocess.CompletedProcess(
        args=[],
        returncode=1,
        stdout="",
        stderr="Comando inválido",
    )

    executor = Executor()
    context = Context()

    with pytest.raises(
        ExecutionError,
        match="Comando inválido",
    ):
        executor.execute(
            make_pipeline(
                make_command(),
            ),
            context,
        )

    assert context.last_exit_code == 1


@patch("core.executor.subprocess.run")
def test_execute_raises_default_execution_error(mock_run):

    mock_run.return_value = subprocess.CompletedProcess(
        args=[],
        returncode=1,
        stdout="",
        stderr="",
    )

    executor = Executor()
    context = Context()

    with pytest.raises(
        ExecutionError,
        match="Falha ao executar o comando.",
    ):
        executor.execute(
            make_pipeline(
                make_command(),
            ),
            context,
        )

    assert context.last_exit_code == 1


def test_build_command_without_implementation():

    command = ParsedCommand(
        info=CommandInfo(
            name="teste",
            description="",
            category="",
            command=None,
        ),
        args=[],
    )

    with pytest.raises(
        ExecutionError,
        match="não possui implementação",
    ):
        Executor._build_command(
            command,
            Target.POWERSHELL,
        )


def test_build_command_without_target():

    command = ParsedCommand(
        info=CommandInfo(
            name="teste",
            description="",
            category="",
            command=CommandTarget(
                {
                    Target.BASH: "ls",
                },
            ),
        ),
        args=[],
    )

    with pytest.raises(
        ExecutionError,
        match="não possui implementação para powershell",
    ):
        Executor._build_command(
            command,
            Target.POWERSHELL,
        )