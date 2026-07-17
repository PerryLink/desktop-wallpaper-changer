import json
from pathlib import Path
from typing import Optional


class Config:
    def __init__(self, base_dir: Optional[Path] = None):
        if base_dir is None:
            base_dir = Path.home()
        self.config_dir = base_dir / ".wallpaper-changer"
        self.cache_dir = self.config_dir / "cache"
        self.config_file = self.config_dir / "config.json"

        self.config_dir.mkdir(exist_ok=True)
        self.cache_dir.mkdir(exist_ok=True)

        self._load_config()

    def _load_config(self):
        if self.config_file.exists():
            with open(self.config_file) as f:
                data = json.load(f)
        else:
            data = {}

        self.unsplash_api_key = data.get("unsplash_api_key", "")
        self.resolution = data.get("resolution", "1920x1080")
        self.query = data.get("query", "nature")
        self.cache_size = data.get("cache_size", 10)

    def save(self):
        data = {
            "unsplash_api_key": self.unsplash_api_key,
            "resolution": self.resolution,
            "query": self.query,
            "cache_size": self.cache_size,
        }
        with open(self.config_file, "w") as f:
            json.dump(data, f, indent=2)
