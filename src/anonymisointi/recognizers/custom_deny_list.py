"""Custom deny list recognizer for user-specified terms."""

from __future__ import annotations

from pathlib import Path

from presidio_analyzer import PatternRecognizer


class CustomDenyListRecognizer(PatternRecognizer):
    """Recognizes terms from a user-provided deny list file.

    The deny list is a plain text file with one term per line.
    Empty lines and lines starting with # are ignored.
    """

    ENTITY_TYPE = "CUSTOM"

    def __init__(
        self,
        deny_list_path: str | Path | None = None,
        deny_list: list[str] | None = None,
        entity_type: str = "CUSTOM",
        language: str = "fi",
    ):
        terms = []
        if deny_list_path:
            path = Path(deny_list_path)
            if path.exists():
                for line in path.read_text(encoding="utf-8").splitlines():
                    line = line.strip()
                    if line and not line.startswith("#"):
                        terms.append(line)
        if deny_list:
            terms.extend(deny_list)

        self.ENTITY_TYPE = entity_type

        super().__init__(
            supported_entity=entity_type,
            deny_list=terms if terms else ["__PLACEHOLDER_EMPTY__"],
            supported_language=language,
            name="Custom Deny List Recognizer",
        )

        # If no terms, the recognizer won't match anything useful
        self._has_terms = bool(terms)

    def analyze(self, text, entities, nlp_artifacts=None):
        if not self._has_terms:
            return []
        return super().analyze(text, entities, nlp_artifacts)
