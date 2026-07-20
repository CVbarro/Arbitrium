import subprocess
from pathlib import Path
from unittest.mock import patch

import pytest

from core import Context, Executor
from core.commands import (
    CommandInfo,
    ParsedCommand,
    ParsedPipeline,
    Redirect,
)
from core.utils import ExecutionError

# ------------------------------------------------------------------
# Helpers
# ------------------------------------------------------------------


def make_command(
    powershell: str = "Get-Location",
    args: list[str] | None = None,
) -> ParsedCommand:
    return ParsedCommand(
        info=CommandInfo(
            powershell=powershell,
            description="Teste",
            category="Teste",
        ),
        args=args or [],
        raw="teste",
    )


def make_pipeline(
    commands: list[ParsedCommand],
    redirect: Redirect | None = None,
) -> ParsedPipeline:
    return ParsedPipeline(
        commands=commands,
        redirect=redirect,
    )


# ------------------------------------------------------------------
# _build_command
# ------------------------------------------------------------------


def test_build_command_without_arguments():
    command = make_command()

    assert (
        Executor._build_command(command)
        == "Get-Location"
    )


def test_build_command_with_arguments():
    command = make_command(
        powershell="Get-Content",
        args=["teste.txt"],
    )

    assert (
        Executor._build_command(command)
        == "Get-Content teste.txt"
    )


# ------------------------------------------------------------------
# _build_pipeline
# ------------------------------------------------------------------


def test_build_pipeline_single_command():
    pipeline = make_pipeline(
        [
            make_command(),
        ]
    )

    assert (
        Executor._build_pipeline(pipeline)
        == "Get-Location"
    )


def test_build_pipeline_multiple_commands():
    pipeline = make_pipeline(
        [
            make_command("Get-Content", ["teste.txt"]),
            make_command("Select-String", ["erro"]),
        ]
    )

    assert (
        Executor._build_pipeline(pipeline)
        == "Get-Content teste.txt | Select-String erro"
    )


@pytest.mark.parametrize(
    ("operator", "target"),
    [
        (">", "saida.txt"),
        (">>", "log.txt"),
        ("2>", "erro.txt"),
        ("2>>", "erro.txt"),
    ],
)
def test_build_pipeline_redirects(
    operator: str,
    target: str,
):
    pipeline = make_pipeline(
        [
            make_command(
                "Get-Content",
                ["teste.txt"],
            ),
        ],
        Redirect(
            operator=operator,
            target=target,
        ),
    )

    assert (
        Executor._build_pipeline(pipeline)
        == f"Get-Content teste.txt {operator} {target}"
    )


def test_build_pipeline_with_redirect():
    pipeline = make_pipeline(
        [
            make_command("Get-Content", ["teste.txt"]),
            make_command("Select-String", ["erro"]),
        ],
        Redirect(
            operator=">",
            target="saida.txt",
        ),
    )

    assert (
        Executor._build_pipeline(pipeline)
        == "Get-Content teste.txt | Select-String erro > saida.txt"
    )


# ------------------------------------------------------------------
# execute
# ------------------------------------------------------------------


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
        make_pipeline([make_command()]),
        context,
    )

    assert result.returncode == 0
    assert result.stdout == "ok"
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
        make_pipeline([make_command()]),
        context,
    )

    mock_run.assert_called_once_with(
        [
            "powershell",
            "-Command",
            "Get-Location",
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
            [
                make_command("Get-Content", ["teste.txt"]),
                make_command("Select-String", ["erro"]),
            ]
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
        make_pipeline([make_command()]),
        context,
    )

    mock_run.assert_called_once_with(
        [
            "powershell",
            "-Command",
            "Get-Location",
        ],
        cwd=Path("C:/Windows"),
        env=context.env,
        text=True,
        capture_output=True,
        check=False,
    )


# ------------------------------------------------------------------
# Errors
# ------------------------------------------------------------------


@patch("core.executor.subprocess.run")
def test_execute_raises_os_error(mock_run):
    mock_run.side_effect = OSError(
        "PowerShell não encontrado"
    )

    executor = Executor()
    context = Context()

    with pytest.raises(
        ExecutionError,
        match="PowerShell não encontrado",
    ):
        executor.execute(
            make_pipeline([make_command()]),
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
            make_pipeline([make_command()]),
            context,
        )

    assert context.last_exit_code == 1