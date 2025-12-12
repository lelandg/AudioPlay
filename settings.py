"""Settings persistence for AudioPlay."""

import json
import os
import sys
from pathlib import Path
from typing import Optional


class SettingsManager:
    """Manages application settings with JSON persistence."""

    DEFAULT_SETTINGS = {
        "last_file": "",
        "volume": 50,
        "auto_start": False,
    }

    def __init__(self):
        self._config_path = self._get_config_path()
        self._settings = self.DEFAULT_SETTINGS.copy()
        self.load()

    def _get_config_path(self) -> Path:
        """Get platform-appropriate config directory."""
        if sys.platform == "win32":
            base = Path(os.environ.get("APPDATA", Path.home()))
        elif sys.platform == "darwin":
            base = Path.home() / "Library" / "Application Support"
        else:
            base = Path(os.environ.get("XDG_CONFIG_HOME", Path.home() / ".config"))

        config_dir = base / "AudioPlay"
        config_dir.mkdir(parents=True, exist_ok=True)
        return config_dir / "settings.json"

    def load(self) -> None:
        """Load settings from disk."""
        if self._config_path.exists():
            try:
                with open(self._config_path, "r", encoding="utf-8") as f:
                    loaded = json.load(f)
                    self._settings.update(loaded)
            except (json.JSONDecodeError, IOError):
                pass

    def save(self) -> None:
        """Save settings to disk."""
        try:
            with open(self._config_path, "w", encoding="utf-8") as f:
                json.dump(self._settings, f, indent=2)
        except IOError:
            pass

    @property
    def last_file(self) -> str:
        return self._settings.get("last_file", "")

    @last_file.setter
    def last_file(self, value: str) -> None:
        self._settings["last_file"] = value
        self.save()

    @property
    def volume(self) -> int:
        return self._settings.get("volume", 50)

    @volume.setter
    def volume(self, value: int) -> None:
        self._settings["volume"] = max(0, min(100, value))
        self.save()

    @property
    def auto_start(self) -> bool:
        return self._settings.get("auto_start", False)

    @auto_start.setter
    def auto_start(self, value: bool) -> None:
        self._settings["auto_start"] = value
        self.save()
