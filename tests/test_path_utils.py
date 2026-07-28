from pathlib import Path

from core.completion import PathUtils
from core.session import Context


def test_split_empty_prefix_returns_current_directory():

    cwd = Path.cwd()

    context = Context(cwd=cwd)

    directory, partial = PathUtils.split(
        "",
        context,
    )

    assert directory == cwd
    assert partial == ""


def test_split_filename_in_current_directory():

    cwd = Path.cwd()

    context = Context(cwd=cwd)

    directory, partial = PathUtils.split(
        "main",
        context,
    )

    assert directory == cwd
    assert partial == "main"


def test_split_relative_directory():

    cwd = Path.cwd()

    context = Context(cwd=cwd)

    directory, partial = PathUtils.split(
        "src/mai",
        context,
    )

    expected = cwd / "src"

    assert directory == expected
    assert partial == "mai"


def test_split_nested_relative_directory():

    cwd = Path.cwd()

    context = Context(cwd=cwd)

    directory, partial = PathUtils.split(
        "src/core/exe",
        context,
    )

    expected = cwd / "src" / "core"

    assert directory == expected
    assert partial == "exe"


def test_split_absolute_path():

    absolute = Path.cwd().anchor

    context = Context(cwd=Path.cwd())

    directory, partial = PathUtils.split(
        str(Path(absolute) / "etc" / "hos"),
        context,
    )

    expected = Path(absolute) / "etc"

    assert directory == expected
    assert partial == "hos"


def test_split_directory_only():

    cwd = Path.cwd()

    context = Context(cwd=cwd)

    directory, partial = PathUtils.split(
        "src/",
        context,
    )

    expected = cwd / "src"

    assert directory == expected
    assert partial == ""


def test_split_dot_directory():

    cwd = Path.cwd()

    context = Context(cwd=cwd)

    directory, partial = PathUtils.split(
        "./mai",
        context,
    )

    assert directory == cwd
    assert partial == "mai"


def test_split_parent_directory():

    cwd = Path.cwd() / "src"

    context = Context(cwd=cwd)

    directory, partial = PathUtils.split(
        "../mai",
        context,
    )

    expected = cwd.parent

    assert directory == expected
    assert partial == "mai"