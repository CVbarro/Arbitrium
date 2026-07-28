
from core.completion import PathMatcher


def test_match_empty_directory_returns_all_entries(tmp_path):

    (tmp_path / "main.py").touch()
    (tmp_path / "README.md").touch()
    (tmp_path / "src").mkdir()

    result = PathMatcher.match(
        tmp_path,
        "",
    )

    names = {path.name for path in result}

    assert names == {
        "main.py",
        "README.md",
        "src",
    }


def test_match_filters_by_prefix(tmp_path):

    (tmp_path / "main.py").touch()
    (tmp_path / "module.py").touch()
    (tmp_path / "README.md").touch()

    result = PathMatcher.match(
        tmp_path,
        "ma",
    )

    names = {path.name for path in result}

    assert names == {
        "main.py",
    }


def test_match_is_case_insensitive(tmp_path):

    (tmp_path / "Main.py").touch()

    lower = PathMatcher.match(
        tmp_path,
        "ma",
    )

    upper = PathMatcher.match(
        tmp_path,
        "MA",
    )

    assert lower == upper


def test_match_returns_directories(tmp_path):

    (tmp_path / "src").mkdir()
    (tmp_path / "scripts").mkdir()

    result = PathMatcher.match(
        tmp_path,
        "s",
    )

    names = {path.name for path in result}

    assert names == {
        "src",
        "scripts",
    }


def test_match_returns_files(tmp_path):

    (tmp_path / "main.py").touch()
    (tmp_path / "module.py").touch()

    result = PathMatcher.match(
        tmp_path,
        "m",
    )

    names = {path.name for path in result}

    assert names == {
        "main.py",
        "module.py",
    }


def test_match_returns_empty_when_directory_does_not_exist(tmp_path):

    result = PathMatcher.match(
        tmp_path / "missing",
        "",
    )

    assert result == []


def test_match_returns_empty_when_no_match(tmp_path):

    (tmp_path / "main.py").touch()

    result = PathMatcher.match(
        tmp_path,
        "xyz",
    )

    assert result == []


def test_match_returns_sorted_results(tmp_path):

    (tmp_path / "z.txt").touch()
    (tmp_path / "a.txt").touch()
    (tmp_path / "m.txt").touch()

    result = PathMatcher.match(
        tmp_path,
        "",
    )

    names = [path.name for path in result]

    assert names == sorted(names)