import pytest

from core.utils import TranslationError, ValidationError

# ------------------------------------------------------------------
# Tradução
# ------------------------------------------------------------------

def test_translate_single_command(shell):
    pipeline = shell.translate("ubi")

    assert len(pipeline.commands) == 1
    assert pipeline.commands[0].info.powershell == "Get-Location"
    assert pipeline.commands[0].args == []
    assert pipeline.commands[0].raw == "ubi"


def test_translate_single_command_with_argument(shell):
    pipeline = shell.translate("loco C:/Users")

    command = pipeline.commands[0]

    assert command.info.powershell == "Set-Location"
    assert command.args == ["C:/Users"]


def test_translate_pipeline_two_commands(shell):
    pipeline = shell.translate("ubi | tabula")

    assert len(pipeline.commands) == 2

    assert pipeline.commands[0].info.powershell == "Get-Location"
    assert pipeline.commands[1].info.powershell == "Format-Table"


def test_translate_pipeline_three_commands(shell):
    pipeline = shell.translate(
        "lege teste.txt | quaere erro | tabula"
    )

    assert len(pipeline.commands) == 3

    assert pipeline.commands[0].info.powershell == "Get-Content"
    assert pipeline.commands[0].args == ["teste.txt"]

    assert pipeline.commands[1].info.powershell == "Select-String"
    assert pipeline.commands[1].args == ["erro"]

    assert pipeline.commands[2].info.powershell == "Format-Table"
    assert pipeline.commands[2].args == []


def test_translate_is_case_insensitive(shell):
    pipeline = shell.translate("UBI")

    assert pipeline.commands[0].info.powershell == "Get-Location"


def test_translate_ignores_surrounding_spaces(shell):
    pipeline = shell.translate("   ubi   ")

    assert pipeline.commands[0].info.powershell == "Get-Location"


# ------------------------------------------------------------------
# Erros
# ------------------------------------------------------------------

def test_translate_empty(shell):
    with pytest.raises(TranslationError):
        shell.translate("")


def test_translate_unknown_command(shell):
    with pytest.raises(TranslationError):
        shell.translate("qualquercoisa")


def test_translate_unknown_command_inside_pipeline(shell):
    with pytest.raises(TranslationError):
        shell.translate("ubi | inexistente")


def test_translate_invalid_quotes(shell):
    with pytest.raises(TranslationError):
        shell.translate('"abc')


# ------------------------------------------------------------------
# Validators
# ------------------------------------------------------------------

def test_translate_runs_validator(shell):
    with pytest.raises(ValidationError):
        shell.translate("loco")


def test_translate_validator_accepts_valid_path(shell):
    pipeline = shell.translate("loco C:/")

    assert pipeline.commands[0].args == ["C:/"]


def test_translate_validator_inside_pipeline(shell):
    with pytest.raises(ValidationError):
        shell.translate("ubi | loco")