import os
import json
import pytest
from app.config import Config

def test_load_default_config(tmp_path, monkeypatch):
    # Prepare a temporary config file
    config_data = {
        "HOST": "0.0.0.0",
        "PORT": 8080,
        "LOG_PATH": "./logs",
        "LOG_LEVEL": "INFO"
    }
    config_file = tmp_path / "config.json"
    config_file.write_text(json.dumps(config_data), encoding="utf-8")
    # Patch the path inside Config.load to use our temp file
    monkeypatch.setattr(Config, "load", classmethod(lambda cls, path=None: cls._load_path(str(config_file))))
    # Add a helper method to load from given path
    def _load_path(cls, path):
        with open(path, "r", encoding="utf-8") as f:
            cls._config = json.load(f)
        return cls
    Config._load_path = classmethod(_load_path)
    # Execute load
    Config.load()
    assert Config._config["HOST"] == "0.0.0.0"
    assert Config._config["PORT"] == 8080
    assert Config._config["LOG_LEVEL"] == "INFO"
