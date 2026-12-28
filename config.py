"""Paths, version and user settings."""
import json, os
from pathlib import Path

VERSION = "1.0.0"
ROOT = Path(__file__).resolve().parent
REGISTRY = ROOT / "registry" / "tools.json"
CATEGORIES = ROOT / "registry" / "categories.json"
HOME = Path(os.environ.get("HEXM_HOME", Path.home() / ".hex-m"))
DIRS = ("venvs", "repos", "bin", "logs")
DEFAULTS = {"page_size": 15, "color": True, "confirm": True}


def load_settings():
    try:
        saved = json.loads((HOME / "config.json").read_text())
        return {k: saved[k] if type(saved.get(k)) is type(v) else v for k, v in DEFAULTS.items()}
    except (OSError, ValueError, AttributeError):
        return dict(DEFAULTS)


def save_settings(settings):
    HOME.mkdir(parents=True, exist_ok=True)
    (HOME / "config.json").write_text(json.dumps(settings, indent=1))
