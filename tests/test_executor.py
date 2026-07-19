import subprocess
from unittest.mock import patch

import pytest

from core import Executor
from core.commands import (
    CommandInfo,
    ParsedCommand,
    ParsedPipeline,
)
from core.utils import ExecutionError

# ------------------------------------------------------------------
# Helpers
# ------------------------------------------------------------------

def make_pipeline(*commands: ParsedCommand) -> ParsedPipeline:
    return ParsedPipeline(commands=list(commands))


def make_command(
    powershell: str,
    args: list[str] | None = None,
) -> ParsedCommand:
    return ParsedCommand(
        info=CommandInfo(
            powershell=powershell,
            description="",
            category="",
        ),
        args=args or [],
        raw="",
    )


# ------------------------------------------------------------------
# Pipeline
# ------------------------------------------------------------------

def test_build_pipeline_single_command():
    pipeline = make_pipeline(
        make_command("Get-Location")
    )

    result = Executor._build_pipeline(pipeline)

    assert result == "Get-Location"


def test_build_pipeline_two_commands():
    pipeline = make_pipeline(
        make_command("Get-Location"),
        make_command("Format-Table"),
    )

    result = Executor._build_pipeline(pipeline)

    assert result == (
        "Get-Location | Format-Table"
    )


def test_build_pipeline_with_arguments():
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

    result = Executor._build_pipeline(pipeline)

    assert result == (
        "Get-Content teste.txt | Select-String erro"
    )


# ------------------------------------------------------------------
# Execução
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

    pipeline = make_pipeline(
        make_command("Get-Location")
    )

    result = executor.execute(pipeline)

    assert result.returncode == 0
    assert result.stdout == "ok"


@patch("core.executor.subprocess.run")
def test_execute_calls_subprocess(mock_run):
    mock_run.return_value = subprocess.CompletedProcess(
        args=[],
        returncode=0,
        stdout="",
        stderr="",
    )

    executor = Executor()

    pipeline = make_pipeline(
        make_command("Get-Location"),
        make_command("Format-Table"),
    )

    executor.execute(pipeline)

    mock_run.assert_called_once_with(
        [
            "powershell",
            "-Command",
            "Get-Location | Format-Table",
        ],
        text=True,
        capture_output=True,
        check=False,
    )


# ------------------------------------------------------------------
# Erros
# ------------------------------------------------------------------

@patch("core.executor.subprocess.run")
def test_execute_raises_execution_error(mock_run):
    mock_run.return_value = subprocess.CompletedProcess(
        args=[],
        returncode=1,
        stdout="",
        stderr="Comando inválido",
    )

    executor = Executor()

    pipeline = make_pipeline(
        make_command("Get-Location")
    )

    with pytest.raises(
        ExecutionError,
        match="Comando inválido",
    ):
        executor.execute(pipeline)