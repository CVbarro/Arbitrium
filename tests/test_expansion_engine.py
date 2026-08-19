from core.commands import (
    CommandInfo,
    CommandTarget,
    ParsedCommand,
    ParsedPipeline,
    Redirect,
    Target,
)
from core.expansion import ExpansionEngine
from core.session import Context


def make_context(
    **variables: str,
) -> Context:

    context = Context()

    context.env.update(
        variables,
    )

    return context


def make_command(
    args: list[str] | None = None,
) -> ParsedCommand:

    target = CommandTarget(
        {
            Target.POWERSHELL: "Get-Content",
        }
    )

    return ParsedCommand(
        info=CommandInfo(
            name="teste",
            description="Teste",
            category="Teste",
            command=target,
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


# ==========================================================
# ENGINE
# ==========================================================


def test_engine_creates_successfully():

    engine = ExpansionEngine()

    assert engine is not None


# ==========================================================
# COMMAND
# ==========================================================


def test_expand_command_arguments():

    context = make_context(
        USER="Cesar",
    )

    engine = ExpansionEngine()

    command = make_command(
        args=["$USER"],
    )

    result = engine.expand_command(
        command,
        context,
    )

    assert result.args == ["Cesar"]


def test_expand_multiple_command_arguments():

    context = make_context(
        USER="Cesar",
        HOME="C:/Users/Cesar",
    )

    engine = ExpansionEngine()

    command = make_command(
        args=[
            "$USER",
            "$HOME",
        ],
    )

    result = engine.expand_command(
        command,
        context,
    )

    assert result.args == [
        "Cesar",
        "C:/Users/Cesar",
    ]


def test_expand_command_preserves_command_info():

    context = make_context(
        USER="Cesar",
    )

    engine = ExpansionEngine()

    command = make_command(
        args=["$USER"],
    )

    result = engine.expand_command(
        command,
        context,
    )

    assert result.info is command.info


def test_expand_command_preserves_raw():

    context = make_context(
        USER="Cesar",
    )

    engine = ExpansionEngine()

    command = make_command(
        args=["$USER"],
    )

    result = engine.expand_command(
        command,
        context,
    )

    assert result.raw == command.raw


def test_expand_command_without_variables():

    context = make_context()

    engine = ExpansionEngine()

    command = make_command(
        args=[
            "hello",
            "world",
        ],
    )

    result = engine.expand_command(
        command,
        context,
    )

    assert result.args == [
        "hello",
        "world",
    ]


# ==========================================================
# PIPELINE
# ==========================================================


def test_expand_pipeline():

    context = make_context(
        USER="Cesar",
    )

    engine = ExpansionEngine()

    pipeline = make_pipeline(
        [
            make_command(
                args=["$USER"],
            ),
            make_command(
                args=["$USER"],
            ),
        ]
    )

    result = engine.expand_pipeline(
        pipeline,
        context,
    )

    assert len(result.commands) == 2

    assert result.commands[0].args == ["Cesar"]
    assert result.commands[1].args == ["Cesar"]


def test_expand_pipeline_preserves_command_count():

    context = make_context()

    engine = ExpansionEngine()

    pipeline = make_pipeline(
        [
            make_command(),
            make_command(),
            make_command(),
        ]
    )

    result = engine.expand_pipeline(
        pipeline,
        context,
    )

    assert len(result.commands) == 3


def test_expand_pipeline_preserves_redirect():

    context = make_context(
        FILE="saida.txt",
    )

    engine = ExpansionEngine()

    redirect = Redirect(
        operator=">",
        target="$FILE",
    )

    pipeline = make_pipeline(
        [
            make_command(),
        ],
        redirect=redirect,
    )

    result = engine.expand_pipeline(
        pipeline,
        context,
    )

    assert result.redirect is not None
    assert result.redirect.operator == ">"
    assert result.redirect.target == "saida.txt"


def test_expand_pipeline_without_redirect():

    context = make_context()

    engine = ExpansionEngine()

    pipeline = make_pipeline(
        [
            make_command(),
        ]
    )

    result = engine.expand_pipeline(
        pipeline,
        context,
    )

    assert result.redirect is None


# ==========================================================
# MISSING VARIABLES
# ==========================================================


def test_missing_variable_becomes_empty():

    context = make_context()

    engine = ExpansionEngine()

    command = make_command(
        args=["$DOES_NOT_EXIST"],
    )

    result = engine.expand_command(
        command,
        context,
    )

    assert result.args == [""]


def test_missing_variable_in_pipeline():

    context = make_context()

    engine = ExpansionEngine()

    pipeline = make_pipeline(
        [
            make_command(
                args=["$DOES_NOT_EXIST"],
            ),
        ]
    )

    result = engine.expand_pipeline(
        pipeline,
        context,
    )

    assert result.commands[0].args == [""]


# ==========================================================
# VARIABLE SYNTAX
# ==========================================================


def test_expand_braced_variable():

    context = make_context(
        USER="Cesar",
    )

    engine = ExpansionEngine()

    command = make_command(
        args=["${USER}"],
    )

    result = engine.expand_command(
        command,
        context,
    )

    assert result.args == ["Cesar"]


def test_expand_variable_inside_argument():

    context = make_context(
        USER="Cesar",
    )

    engine = ExpansionEngine()

    command = make_command(
        args=["Olá-$USER"],
    )

    result = engine.expand_command(
        command,
        context,
    )

    assert result.args == ["Olá-Cesar"]


# ==========================================================
# IMUTABILIDADE
# ==========================================================


def test_expand_command_does_not_modify_original():

    context = make_context(
        USER="Cesar",
    )

    engine = ExpansionEngine()

    command = make_command(
        args=["$USER"],
    )

    result = engine.expand_command(
        command,
        context,
    )

    assert command.args == ["$USER"]
    assert result.args == ["Cesar"]


def test_expand_pipeline_does_not_modify_original():

    context = make_context(
        USER="Cesar",
    )

    engine = ExpansionEngine()

    command = make_command(
        args=["$USER"],
    )

    pipeline = make_pipeline(
        [command],
    )

    result = engine.expand_pipeline(
        pipeline,
        context,
    )

    assert pipeline.commands[0].args == ["$USER"]
    assert result.commands[0].args == ["Cesar"]


# ==========================================================
# MULTIPLE OCCURRENCES
# ==========================================================


def test_expand_multiple_occurrences():

    context = make_context(
        USER="Cesar",
    )

    engine = ExpansionEngine()

    command = make_command(
        args=[
            "$USER-$USER",
        ],
    )

    result = engine.expand_command(
        command,
        context,
    )

    assert result.args == [
        "Cesar-Cesar",
    ]