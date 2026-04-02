"""Consistent placeholder mapping for anonymized entities."""

from __future__ import annotations

import json
from pathlib import Path


class MappingManager:
    """Manages consistent placeholder assignment for detected entities.

    Same surface form always gets the same placeholder, even across sessions
    when a previous mapping file is loaded.
    """

    def __init__(self, existing_mapping_path: str | Path | None = None):
        # entity_type -> {surface_form_lower: placeholder}
        self._entities: dict[str, dict[str, str]] = {}
        # entity_type -> next counter
        self._counters: dict[str, int] = {}

        if existing_mapping_path:
            self._load(Path(existing_mapping_path))

    def _load(self, path: Path) -> None:
        """Load a previous mapping file."""
        if not path.exists():
            return
        data = json.loads(path.read_text(encoding="utf-8"))
        self._entities = {
            etype: {k.lower(): v for k, v in forms.items()}
            for etype, forms in data.get("entities", {}).items()
        }
        self._counters = data.get("counters", {})

    def get_placeholder(self, entity_type: str, surface_form: str) -> str:
        """Get or create a consistent placeholder for the given entity.

        Args:
            entity_type: Presidio entity type (PERSON, ORG, etc.)
            surface_form: The original text that was detected.

        Returns:
            Placeholder string like [PERSON-1].
        """
        key = surface_form.lower().strip()
        if not key:
            return f"[{entity_type}]"

        if entity_type not in self._entities:
            self._entities[entity_type] = {}
            self._counters[entity_type] = 0

        forms = self._entities[entity_type]

        # Exact match
        if key in forms:
            return f"[{forms[key]}]"

        # Substring match: if "matti" is a substring of an existing "matti virtanen"
        # or vice versa, reuse the same placeholder
        for existing_key, placeholder in forms.items():
            if key in existing_key or existing_key in key:
                forms[key] = placeholder
                return f"[{placeholder}]"

        # New entity — assign next counter
        self._counters[entity_type] += 1
        placeholder = f"{entity_type}-{self._counters[entity_type]}"
        forms[key] = placeholder
        return f"[{placeholder}]"

    def save(self, path: str | Path) -> None:
        """Save mapping to JSON file."""
        data = {
            "version": 1,
            "entities": self._entities,
            "counters": self._counters,
        }
        Path(path).write_text(
            json.dumps(data, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

    def get_entity_table(self) -> list[dict[str, str]]:
        """Return all mappings as a flat list for display."""
        rows = []
        for entity_type, forms in self._entities.items():
            seen_placeholders = set()
            for surface_form, placeholder in forms.items():
                if placeholder not in seen_placeholders:
                    rows.append(
                        {
                            "type": entity_type,
                            "original": surface_form,
                            "placeholder": f"[{placeholder}]",
                        }
                    )
                    seen_placeholders.add(placeholder)
        return rows
