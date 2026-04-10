"""Configuration loading for the pseudonymization tool."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

import yaml

from anonymisointi.pipeline import DEFAULT_ENTITIES


@dataclass
class Config:
    """Pseudonymization configuration."""

    language: str = "fi"
    threshold: float = 0.4
    entities: list[str] = field(default_factory=lambda: list(DEFAULT_ENTITIES))
    deny_list_path: str | None = None
    placeholder_format: str = "[{entity_type}-{index}]"


def load_config(config_path: str | Path | None = None) -> Config:
    """Load configuration from YAML file.

    Priority:
    1. Explicit config_path
    2. ~/.anonymisointi/config.yaml
    3. Built-in defaults
    """
    paths_to_try = []
    if config_path:
        paths_to_try.append(Path(config_path))
    paths_to_try.append(Path.home() / ".anonymisointi" / "config.yaml")

    for path in paths_to_try:
        if path.exists():
            data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
            return Config(
                language=data.get("language", "fi"),
                threshold=data.get("threshold", 0.4),
                entities=data.get("entities", list(DEFAULT_ENTITIES)),
                deny_list_path=data.get("deny_list_path"),
                placeholder_format=data.get(
                    "placeholder_format", "[{entity_type}-{index}]"
                ),
            )

    return Config()
