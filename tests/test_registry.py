from core import CommandRegistry
from core.commands import Target
from core.utils import Validators

# ------------------------------------------------------------------
# all()
# ------------------------------------------------------------------

def test_all_returns_dictionary():
    commands = CommandRegistry.all()

    assert isinstance(commands, dict)


def test_all_is_not_empty():
    commands = CommandRegistry.all()

    assert len(commands) > 0


# ------------------------------------------------------------------
# get()
# ------------------------------------------------------------------

def test_get_existing_command():
    command = CommandRegistry.get("ubi")

    assert command is not None
    assert (
        command.command.get(Target.POWERSHELL)
        == "Get-Location"
    )


def test_get_unknown_command():
    command = CommandRegistry.get("inexistente")

    assert command is None


# ------------------------------------------------------------------
# exists()
# ------------------------------------------------------------------

def test_exists_returns_true():
    assert CommandRegistry.exists("ubi")


def test_exists_returns_false():
    assert not CommandRegistry.exists("inexistente")


# ------------------------------------------------------------------
# CommandInfo
# ------------------------------------------------------------------

def test_loco_uses_one_path_validator():
    command = CommandRegistry.get("loco")

    assert command is not None
    assert command.validator is Validators.one_path


def test_ubi_has_no_args_validator():
    command = CommandRegistry.get("ubi")

    assert command is not None
    assert command.validator is Validators.no_args


def test_filii_has_no_validator():
    command = CommandRegistry.get("filii")

    assert command is not None
    assert command.validator is None


def test_command_category():
    command = CommandRegistry.get("ubi")

    assert command is not None
    assert command.category == "Navegação e arquivos"


def test_command_description():
    command = CommandRegistry.get("ubi")

    assert command is not None
    assert (
        command.description
        == "Mostra qual é o diretório atual."
    )


def test_nexus_maps_to_test_net_connection():
    info = CommandRegistry.get("nexus")

    assert info is not None
    assert (
        info.command.get(Target.POWERSHELL)
        == "Test-NetConnection"
    )