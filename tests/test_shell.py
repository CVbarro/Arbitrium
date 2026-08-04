import pytest

from core.commands import Target
from core.utils import TranslationError, ValidationError

# ------------------------------------------------------------------
# Tradução
# ------------------------------------------------------------------


def test_translate_valid_command(shell):
    pipeline = shell.translate("ubi")

    assert len(pipeline.commands) == 1

    command = pipeline.commands[0]

    assert (
        command.info.command.get(Target.POWERSHELL)
        == "Get-Location"
    )
    assert command.args == []
    assert command.raw == "ubi"

    assert pipeline.redirect is None


def test_translate_with_argument(shell):
    pipeline = shell.translate("loco C:/Users")

    command = pipeline.commands[0]

    assert (
        command.info.command.get(Target.POWERSHELL)
        == "Set-Location"
    )
    assert command.args == ["C:/Users"]

    assert pipeline.redirect is None


def test_translate_multiple_arguments(shell):
    pipeline = shell.translate("filii pasta1 pasta2")

    command = pipeline.commands[0]

    assert command.args == ["pasta1", "pasta2"]


def test_translate_is_case_insensitive(shell):
    pipeline = shell.translate("UBI")

    command = pipeline.commands[0]

    assert (
        command.info.command.get(Target.POWERSHELL)
        == "Get-Location"
    )


def test_translate_ignores_surrounding_spaces(shell):
    pipeline = shell.translate("   ubi   ")

    command = pipeline.commands[0]

    assert (
        command.info.command.get(Target.POWERSHELL)
        == "Get-Location"
    )


def test_translate_pipeline(shell):
    pipeline = shell.translate(
        "lege teste.txt | quaere erro"
    )

    assert len(pipeline.commands) == 2

    assert (
        pipeline.commands[0]
        .info.command.get(Target.POWERSHELL)
        == "Get-Content"
    )
    assert pipeline.commands[0].args == ["teste.txt"]

    assert (
        pipeline.commands[1]
        .info.command.get(Target.POWERSHELL)
        == "Select-String"
    )
    assert pipeline.commands[1].args == ["erro"]

    assert pipeline.redirect is None


def test_translate_three_command_pipeline(shell):
    pipeline = shell.translate(
        "ubi | quaere Users | ubi"
    )

    assert len(pipeline.commands) == 3


# ------------------------------------------------------------------
# Validators
# ------------------------------------------------------------------


def test_translate_runs_validator(shell):
    with pytest.raises(ValidationError):
        shell.translate("loco")


def test_translate_validator_accepts_valid_path(shell):
    pipeline = shell.translate("loco C:/")

    command = pipeline.commands[0]

    assert command.args == ["C:/"]


# ------------------------------------------------------------------
# Redirecionamentos
# ------------------------------------------------------------------


def test_translate_stdout_redirect(shell):
    pipeline = shell.translate(
        "lege teste.txt > saida.txt"
    )

    assert pipeline.redirect is not None
    assert pipeline.redirect.operator == ">"
    assert pipeline.redirect.target == "saida.txt"


def test_translate_append_redirect(shell):
    pipeline = shell.translate(
        "lege teste.txt >> log.txt"
    )

    assert pipeline.redirect is not None
    assert pipeline.redirect.operator == ">>"
    assert pipeline.redirect.target == "log.txt"


def test_translate_stderr_redirect(shell):
    pipeline = shell.translate(
        "lege teste.txt 2> erro.txt"
    )

    assert pipeline.redirect is not None
    assert pipeline.redirect.operator == "2>"
    assert pipeline.redirect.target == "erro.txt"


def test_translate_stderr_append_redirect(shell):
    pipeline = shell.translate(
        "lege teste.txt 2>> erro.txt"
    )

    assert pipeline.redirect is not None
    assert pipeline.redirect.operator == "2>>"
    assert pipeline.redirect.target == "erro.txt"


def test_translate_pipeline_with_redirect(shell):
    pipeline = shell.translate(
        "lege teste.txt | quaere erro > saida.txt"
    )

    assert len(pipeline.commands) == 2

    assert pipeline.redirect is not None
    assert pipeline.redirect.operator == ">"
    assert pipeline.redirect.target == "saida.txt"


# ------------------------------------------------------------------
# Erros
# ------------------------------------------------------------------


def test_translate_empty(shell):
    with pytest.raises(TranslationError):
        shell.translate("")


def test_translate_only_spaces(shell):
    with pytest.raises(TranslationError):
        shell.translate("     ")


def test_translate_unknown_command(shell):
    with pytest.raises(TranslationError):
        shell.translate("qualquercoisa")


def test_translate_invalid_quotes(shell):
    with pytest.raises(TranslationError):
        shell.translate('"abc')


def test_translate_redirect_without_target(shell):
    with pytest.raises(TranslationError):
        shell.translate("lege teste.txt >")


def test_translate_invalid_pipeline(shell):
    with pytest.raises(TranslationError):
        shell.translate("ubi | | lege")


# ------------------------------------------------------------------
# Tokenizer
# ------------------------------------------------------------------


def test_tokenize_simple(shell):
    assert shell._tokenize("ubi") == ["ubi"]


def test_tokenize_multiple_arguments(shell):
    assert shell._tokenize(
        "loco pasta arquivo"
    ) == [
        "loco",
        "pasta",
        "arquivo",
    ]


def test_tokenize_windows_path(shell):
    assert shell._tokenize(
        r"loco C:\Users\delta\Desktop"
    ) == [
        "loco",
        r"C:\Users\delta\Desktop",
    ]


def test_tokenize_double_quotes(shell):
    assert shell._tokenize(
        'lege "C:\\Program Files\\teste.txt"'
    ) == [
        "lege",
        r"C:\Program Files\teste.txt",
    ]


def test_tokenize_single_quotes(shell):
    assert shell._tokenize(
        "lege 'arquivo teste.txt'"
    ) == [
        "lege",
        "arquivo teste.txt",
    ]


def test_tokenize_multiple_quoted_arguments(shell):
    assert shell._tokenize(
        'copy "arquivo 1.txt" "arquivo 2.txt"'
    ) == [
        "copy",
        "arquivo 1.txt",
        "arquivo 2.txt",
    ]


def test_tokenize_unclosed_quotes(shell):
    with pytest.raises(TranslationError):
        shell._tokenize(
            'lege "arquivo'
        )