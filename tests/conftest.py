import pytest

from core import Shell


@pytest.fixture
def shell():
    return Shell()