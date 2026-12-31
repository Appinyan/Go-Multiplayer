"""load and save user settings as json.

missing or bad files fall back to defaults.
"""

import json
import os
import sys
from pathlib import Path

from pyray import ffi

APP_DIR_NAME = "go-multiplayer"
SETTINGS_FILE_NAME = "settings.json"

DEFAULT_MUSIC = 0.8
DEFAULT_SFX = 0.8


def config_dir() -> Path:
    """per-user config directory for this game"""
    if sys.platform == "win32":
        base = Path(os.environ.get("APPDATA", Path.home()))
    else:
        xdg = os.environ.get("XDG_CONFIG_HOME")
        base = Path(xdg) if xdg else Path.home() / ".config"
    return base / APP_DIR_NAME


def settings_path() -> Path:
    return config_dir() / SETTINGS_FILE_NAME


def clamp_volume(value: object, default: float) -> float:
    """keep a volume in 0..1. bad values become default"""
    try:
        number = float(value)
    except (TypeError, ValueError):
        return default
    if number < 0.0:
        return 0.0
    if number > 1.0:
        return 1.0
    return number


def load_settings(path: Path | None = None) -> dict[str, float]:
    """read settings.json. defaults if missing or unreadable"""
    path = settings_path() if path is None else path
    data: dict[str, float] = {
        "music": DEFAULT_MUSIC,
        "sfx": DEFAULT_SFX,
    }
    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return data
    if not isinstance(raw, dict):
        return data
    data["music"] = clamp_volume(raw.get("music"), DEFAULT_MUSIC)
    data["sfx"] = clamp_volume(raw.get("sfx"), DEFAULT_SFX)
    return data


def save_settings(
    music: float,
    sfx: float,
    path: Path | None = None,
) -> None:
    """write settings.json. creates the config directory if needed"""
    path = settings_path() if path is None else path
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "music": clamp_volume(music, DEFAULT_MUSIC),
        "sfx": clamp_volume(sfx, DEFAULT_SFX),
    }
    tmp = path.with_suffix(".tmp")
    text = json.dumps(payload, indent=2) + "\n"
    tmp.write_text(text, encoding="utf-8")
    tmp.replace(path)


class SettingsState:
    """
    slider values for the settings screen

    values in cffi float pointers because raygui writes through them
    """

    def __init__(self) -> None:
        data = load_settings()
        self.music = ffi.new("float *", data["music"])
        self.sfx = ffi.new("float *", data["sfx"])

    def save(self) -> None:
        save_settings(self.music[0], self.sfx[0])


def _self_check() -> None:
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as tmp:
        path = Path(tmp) / SETTINGS_FILE_NAME
        loaded = load_settings(path)
        assert loaded == {"music": DEFAULT_MUSIC, "sfx": DEFAULT_SFX}

        save_settings(0.25, 1.5, path)
        loaded = load_settings(path)
        assert loaded == {"music": 0.25, "sfx": 1.0}

        path.write_text("{not json", encoding="utf-8")
        loaded = load_settings(path)
        assert loaded == {"music": DEFAULT_MUSIC, "sfx": DEFAULT_SFX}

        path.write_text('{"music": "loud", "sfx": -2}', encoding="utf-8")
        loaded = load_settings(path)
        assert loaded == {"music": DEFAULT_MUSIC, "sfx": 0.0}


if __name__ == "__main__":
    _self_check()
    print("settings self-check ok")
