from core import Shell


def test_translate_alias():

    shell = Shell()

    pipeline = shell.translate("ls .")

    assert len(pipeline.commands) == 1
    assert pipeline.commands[0].info.name == "filii"
    assert pipeline.commands[0].args == ["."]


def test_translate_alias_with_arguments():

    shell = Shell()

    pipeline = shell.translate(
        "ls src"
    )

    command = pipeline.commands[0]

    assert command.info.name == "filii"
    assert command.args == ["src"]


def test_translate_alias_inside_pipeline():

    shell = Shell()

    pipeline = shell.translate(
        "ls . | grep py"
    )

    assert len(pipeline.commands) == 2

    assert pipeline.commands[0].info.name == "filii"
    assert pipeline.commands[0].args == ["."]

    assert pipeline.commands[1].info.name == "quaere"
    assert pipeline.commands[1].args == ["py"]


def test_translate_non_alias_is_unchanged():

    shell = Shell()

    pipeline = shell.translate(
        "filii ."
    )

    assert len(pipeline.commands) == 1

    assert pipeline.commands[0].info.name == "filii"
    assert pipeline.commands[0].args == ["."]


def test_translate_multiple_aliases():

    shell = Shell()

    pipeline = shell.translate(
        "dir . | cat README.md"
    )

    assert len(pipeline.commands) == 2

    assert pipeline.commands[0].info.name == "filii"
    assert pipeline.commands[0].args == ["."]

    assert pipeline.commands[1].info.name == "lege"
    assert pipeline.commands[1].args == ["README.md"]