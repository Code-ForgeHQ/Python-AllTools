import pytest

from python_alltools.automation.files import atomic_write_text, iter_files
from python_alltools.networking.urls import inspect_url


def test_atomic_write_and_file_iterator(tmp_path):
    output = atomic_write_text(tmp_path / "nested" / "data.txt", "hello", create_parents=True)
    assert output.read_text(encoding="utf-8") == "hello"
    assert list(iter_files(tmp_path, patterns=("*.txt",))) == [output]


def test_url_inspection_rejects_credentials():
    info = inspect_url("https://example.com:8443/path?q=1")
    assert info.host == "example.com"
    assert info.port == 8443
    with pytest.raises(ValueError):
        inspect_url("https://user:pass@example.com/")
