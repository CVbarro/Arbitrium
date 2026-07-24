import pytest

from core import BuiltinExecutor, Context
from core.shell import Shell


@pytest.fixture
def shell():
    return Shell()

@pytest.fixture
def builtin_executor():
    return BuiltinExecutor()

@pytest.fixture
def context():
    return Context()