from pathlib import Path

from core.completion import PathFormatter
from core.session import Context


def test_format_empty_list_returns_empty_list():

    context = Context(
        cwd=Path.cwd(),
    )

    result = PathFormatter.format(
        [],
        context,
    )

    assert result == []


def test_format_file(tmp_path):

    file = tmp_path / "main.py"
    file.touch()

    context = Context(
        cwd=tmp_path,
    )

    result = PathFormatter.format(
        [
            file,
        ],
        context,
    )

    assert result == [
        "main.py",
    ]


def test_format_directory_appends_separator(tmp_path):

    src = tmp_path / "src"
    src.mkdir()

    context = Context(
        cwd=tmp_path,
    )

    result = PathFormatter.format(
        [
            src,
        ],
        context,
    )

    assert result == [
        "src/",
    ]


def test_format_multiple_paths_are_sorted(tmp_path):

    src = tmp_path / "src"
    src.mkdir()

    (tmp_path / "z.py").touch()
    (tmp_path / "a.py").touch()
    (tmp_path / "m.py").touch()

    context = Context(
        cwd=tmp_path,
    )

    result = PathFormatter.format(
        [
            tmp_path / "z.py",
            tmp_path / "a.py",
            src,
            tmp_path / "m.py",
        ],
        context,
    )

    assert result == [
        "src/",
        "a.py",
        "m.py",
        "z.py",
    ]


def test_format_relative_paths(tmp_path):

    src = tmp_path / "src"
    src.mkdir()

    file = src / "main.py"
    file.touch()

    context = Context(
        cwd=tmp_path,
    )

    result = PathFormatter.format(
        [
            file,
        ],
        context,
    )

    assert result == [
        "src/main.py",
    ]


def test_format_directory_inside_relative_path(tmp_path):

    src = tmp_path / "src"
    src.mkdir()

    core = src / "core"
    core.mkdir()

    context = Context(
        cwd=tmp_path,
    )

    result = PathFormatter.format(
        [
            core,
        ],
        context,
    )

    assert result == [
        "src/core/",
    ]


def test_directories_are_listed_before_files(tmp_path):

    (tmp_path / "b.py").touch()

    directory = tmp_path / "a"
    directory.mkdir()

    context = Context(
        cwd=tmp_path,
    )

    result = PathFormatter.format(
        [
            tmp_path / "b.py",
            directory,
        ],
        context,
    )

    assert result == [
        "a/",
        "b.py",
    ]