import pytest

from core.utils import TranslationError, ValidationError

# ------------------------------------------------------------------
# Tradução
# ------------------------------------------------------------------

def test_translate_valid_command(shell):
    command = shell.translate("ubi")

    assert command.info.powershell == "Get-Location"
    assert command.args == []
    assert command.raw == "ubi"


def test_translate_with_argument(shell):
    command = shell.translate("loco C:/Users")

    assert command.info.powershell == "Set-Location"
    assert command.args == ["C:/Users"]


def test_translate_multiple_arguments(shell):
    command = shell.translate("filii pasta1 pasta2")

    assert command.args == ["pasta1", "pasta2"]


def test_translate_is_case_insensitive(shell):
    command = shell.translate("UBI")

    assert command.info.powershell == "Get-Location"


def test_translate_ignores_surrounding_spaces(shell):
    command = shell.translate("   ubi   ")

    assert command.info.powershell == "Get-Location"


# ------------------------------------------------------------------
# Erros
# ------------------------------------------------------------------

def test_translate_empty(shell):
    with pytest.raises(TranslationError):
        shell.translate("")


def test_translate_unknown_command(shell):
    with pytest.raises(TranslationError):
        shell.translate("qualquercoisa")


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
    command = shell.translate("loco C:/")

    assert command.args == ["C:/"]