"""Load the shared settings from configs/config.yaml."""
from __future__ import annotations

from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]
CONFIG_PATH = REPO_ROOT / "configs" / "config.yaml"
MOCK_DIR = REPO_ROOT / "data" / "mock"


def load_config(path: str | Path | None = None) -> dict:
    """Return the project configuration as a dictionary."""
    with open(path or CONFIG_PATH, encoding="utf-8") as f:
        return yaml.safe_load(f)
