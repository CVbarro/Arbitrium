
from core.completion import PathProvider
from core.session import Context


def test_complete_returns_matching_files(tmp_path):

    (tmp_path / "main.py").touch()
    (tmp_path / "module.py").touch()
    (tmp_path / "README.md").touch()

    context = Context(
        cwd=tmp_path,
    )

    provider = PathProvider()

    result = provider.complete(
        "ma",
        context,
    )

    assert result == [
        "main.py",
    ]


def test_complete_returns_matching_directories(tmp_path):

    (tmp_path / "src").mkdir()
    (tmp_path / "scripts").mkdir()

    context = Context(
        cwd=tmp_path,
    )

    provider = PathProvider()

    result = provider.complete(
        "s",
        context,
    )

    assert result == [
        "scripts/",
        "src/",
    ]


def test_complete_returns_relative_paths(tmp_path):

    (tmp_path / "src").mkdir()
    (tmp_path / "src" / "main.py").touch()

    context = Context(
        cwd=tmp_path,
    )

    provider = PathProvider()

    result = provider.complete(
        "src/ma",
        context,
    )

    assert result == [
        "src/main.py",
    ]


def test_complete_returns_empty_when_directory_does_not_exist(tmp_path):

    context = Context(
        cwd=tmp_path,
    )

    provider = PathProvider()

    result = provider.complete(
        "missing/test",
        context,
    )

    assert result == []


def test_complete_returns_empty_when_no_match(tmp_path):

    (tmp_path / "main.py").touch()

    context = Context(
        cwd=tmp_path,
    )

    provider = PathProvider()

    result = provider.complete(
        "xyz",
        context,
    )

    assert result == []


def test_complete_returns_all_entries_for_empty_prefix(tmp_path):

    (tmp_path / "main.py").touch()
    (tmp_path / "README.md").touch()
    (tmp_path / "src").mkdir()

    context = Context(
        cwd=tmp_path,
    )

    provider = PathProvider()

    result = provider.complete(
        "",
        context,
    )

    assert result == [
        "src/",
        "main.py",
        "README.md",
    ]


def test_complete_is_case_insensitive(tmp_path):

    (tmp_path / "Main.py").touch()

    context = Context(
        cwd=tmp_path,
    )

    provider = PathProvider()

    lower = provider.complete(
        "ma",
        context,
    )

    upper = provider.complete(
        "MA",
        context,
    )

    assert lower == upper