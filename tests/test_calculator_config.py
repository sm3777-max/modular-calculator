import pytest
from app.calculator_config import load_config
from app.exceptions import ConfigurationError

def test_load_config_success(monkeypatch):
    monkeypatch.setenv("HISTORY_FILE_PATH", "test.csv")
    config = load_config()
    assert config["HISTORY_FILE_PATH"] == "test.csv"

def test_load_config_missing_variable(monkeypatch):
    monkeypatch.delenv("HISTORY_FILE_PATH", raising=False)
    with pytest.raises(ConfigurationError, match="HISTORY_FILE_PATH is not set"):
        load_config()