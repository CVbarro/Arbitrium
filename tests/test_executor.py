import subprocess
from unittest.mock import patch

import pytest

from core import Executor
from core.commands import CommandInfo, ParsedCommand
from core.utils import ExecutionError

# ------------------------------------------------------------------
# Helpers
# ------------------------------------------------------------------

def make_command(args: list[str] | None = None) -> ParsedCommand:
    return ParsedCommand(
        info=CommandInfo(
            powershell="Get-Location",
            description="Mostra o diretório atual.",
            category="Navegação",
        ),
        args=args or [],
        raw="ubi",
    )


# ------------------------------------------------------------------
# Execução
# ------------------------------------------------------------------

@patch("core.executor.subprocess.run")
def test_execute_success(mock_run):
    mock_run.return_value = subprocess.CompletedProcess(
        args=[],
        returncode=0,
        stdout="C:\\Users\\delta\n",
        stderr="",
    )

    executor = Executor()
    command = make_command()

    result = executor.execute(command)

    assert result.returncode == 0
    assert result.stdout == "C:\\Users\\delta\n"


@patch("core.executor.subprocess.run")
def test_execute_calls_subprocess(mock_run):
    mock_run.return_value = subprocess.CompletedProcess(
        args=[],
        returncode=0,
        stdout="",
        stderr="",
    )

    executor = Executor()
    command = make_command()

    executor.execute(command)

    mock_run.assert_called_once_with(
        [
            "powershell",
            "-Command",
            "Get-Location",
        ],
        text=True,
        capture_output=True,
        check=False,
    )


@patch("core.executor.subprocess.run")
def test_execute_passes_arguments(mock_run):
    mock_run.return_value = subprocess.CompletedProcess(
        args=[],
        returncode=0,
        stdout="",
        stderr="",
    )

    executor = Executor()
    command = make_command(["C:/Users"])

    executor.execute(command)

    mock_run.assert_called_once_with(
        [
            "powershell",
            "-Command",
            "Get-Location",
            "C:/Users",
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
    command = make_command()

    with pytest.raises(
        ExecutionError,
        match="Comando inválido",
    ):
        executor.execute(command)