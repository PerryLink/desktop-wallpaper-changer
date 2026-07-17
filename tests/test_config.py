import json
from pathlib import Path
import pytest
from wallpaper_changer.config import Config


def test_config_creates_directory(tmp_path, monkeypatch):
    monkeypatch.setenv("HOME", str(tmp_path))
    monkeypatch.setenv("USERPROFILE", str(tmp_path))
    config = Config(base_dir=tmp_path)
    assert config.config_dir.exists()
    assert config.cache_dir.exists()


def test_config_loads_defaults(tmp_path):
    config = Config(base_dir=tmp_path)
    assert config.resolution == "1920x1080"
    assert config.query == "nature"
    assert config.cache_size == 10


def test_config_save_and_reload(tmp_path):
    config = Config(base_dir=tmp_path)
    config.query = "mountains"
    config.save()

    config2 = Config(base_dir=tmp_path)
    assert config2.query == "mountains"


def test_config_partial_file(tmp_path):
    config_dir = tmp_path / ".wallpaper-changer"
    config_dir.mkdir()
    config_file = config_dir / "config.json"
    config_file.write_text(json.dumps({"query": "city"}))

    config = Config(base_dir=tmp_path)
    assert config.query == "city"
    assert config.resolution == "1920x1080"
