import pytest

from core.utils import ValidationError, Validators

# ------------------------------------------------------------------
# no_args
# ------------------------------------------------------------------

def test_no_args_accepts_empty_list():
    Validators.no_args([])


def test_no_args_rejects_arguments():
    with pytest.raises(ValidationError):
        Validators.no_args(["abc"])


# ------------------------------------------------------------------
# one_path
# ------------------------------------------------------------------

def test_one_path_accepts_one_path():
    Validators.one_path(["C:/"])


def test_one_path_rejects_empty_list():
    with pytest.raises(ValidationError):
        Validators.one_path([])


def test_one_path_rejects_multiple_paths():
    with pytest.raises(ValidationError):
        Validators.one_path(["C:/", "D:/"])


# ------------------------------------------------------------------
# one_host
# ------------------------------------------------------------------

def test_one_host_accepts_one_host():
    Validators.one_host(["google.com"])


def test_one_host_rejects_empty_list():
    with pytest.raises(ValidationError):
        Validators.one_host([])


def test_one_host_rejects_multiple_hosts():
    with pytest.raises(ValidationError):
        Validators.one_host(["google.com", "github.com"])


# ------------------------------------------------------------------
# one_process
# ------------------------------------------------------------------

def test_one_process_accepts_one_process():
    Validators.one_process(["notepad"])


def test_one_process_rejects_empty_list():
    with pytest.raises(ValidationError):
        Validators.one_process([])


def test_one_process_rejects_multiple_processes():
    with pytest.raises(ValidationError):
        Validators.one_process(["notepad", "chrome"])


# ------------------------------------------------------------------
# one_service
# ------------------------------------------------------------------

def test_one_service_accepts_one_service():
    Validators.one_service(["Spooler"])


def test_one_service_rejects_empty_list():
    with pytest.raises(ValidationError):
        Validators.one_service([])


def test_one_service_rejects_multiple_services():
    with pytest.raises(ValidationError):
        Validators.one_service(["Spooler", "BITS"])


# ------------------------------------------------------------------
# one_module
# ------------------------------------------------------------------

def test_one_module_accepts_one_module():
    Validators.one_module(["PSReadLine"])


def test_one_module_rejects_empty_list():
    with pytest.raises(ValidationError):
        Validators.one_module([])


def test_one_module_rejects_multiple_modules():
    with pytest.raises(ValidationError):
        Validators.one_module(["PSReadLine", "Pester"])