"""Shared configuration loader for FTL26."""

from pathlib import Path
from typing import Any, Dict, Optional
import yaml


def get_project_root() -> Path:
    """Return the repository root directory."""
    return Path(__file__).resolve().parents[2]


def load_yaml_config(relative_path: str, config_path: Optional[Path] = None) -> Dict[str, Any]:
    """Load a YAML configuration file from the project configs directory or an explicit path."""
    target = Path(config_path) if config_path is not None else get_project_root() / relative_path
    with target.open("r", encoding="utf-8") as handle:
        return yaml.safe_load(handle)

