"""Custom deny list recognizer with Finnish suffix-aware matching."""

from __future__ import annotations

import re
from pathlib import Path

from presidio_analyzer import EntityRecognizer, RecognizerResult
from presidio_analyzer.nlp_engine import NlpArtifacts


# Common Finnish noun/name suffixes (cases + possessive)
_FI_SUFFIXES = (
    "n",       # genitive: Aleksin
    "a", "ä",  # partitive: Aleksia
    "lle",     # allative: Aleksille
    "lta", "ltä",  # ablative: Aleksilta
    "lla", "llä",  # adessive: Aleksilla
    "sta", "stä",  # elative: Aleksista
    "ssa", "ssä",  # inessive: Aleksissa
    "an", "en", "in", "on", "un",  # illative
    "na", "nä",  # essive: Aleksina
    "ksi",     # translative: Aleksiksi
    "tta", "ttä",  # abessive
    "ne",      # comitative
)


def _build_pattern(term: str) -> str:
    """Build a regex pattern that matches a term and its Finnish inflected forms."""
    escaped = re.escape(term)
    # Match the base form or base + any Finnish suffix
    suffix_alts = "|".join(re.escape(s) for s in _FI_SUFFIXES)
    return rf"\b{escaped}(?:{suffix_alts})?\b"


class CustomDenyListRecognizer(EntityRecognizer):
    """Recognizes terms from a user-provided deny list file.

    Supports Finnish inflection: adding "Aleksi" also catches "Aleksin",
    "Aleksille", "Aleksia", etc.

    File format — one term per line, or group names for one person:

        # Osallistujat / Participants
        Aleksi
        Pirre, Pirita
        Maikku, Maija, Maija Virtanen

    Lines starting with # are comments. Comma-separated names on one line
    are treated as aliases for the same person.
    """

    def __init__(
        self,
        deny_list_path: str | Path | None = None,
        deny_list: list[str] | None = None,
        entity_type: str = "PERSON",
        language: str = "fi",
    ):
        super().__init__(
            supported_entities=[entity_type],
            supported_language=language,
            name="Custom Deny List Recognizer",
        )
        self._entity_type = entity_type

        # List of (compiled_pattern, group_label)
        # group_label groups aliases so they get the same placeholder
        self._patterns: list[tuple[re.Pattern, str]] = []

        raw_lines = []
        if deny_list_path:
            path = Path(deny_list_path)
            if path.exists():
                raw_lines = path.read_text(encoding="utf-8").splitlines()
        if deny_list:
            raw_lines.extend(deny_list)

        for line in raw_lines:
            line = line.strip()
            if not line or line.startswith("#"):
                continue

            # Split by comma for alias groups
            aliases = [a.strip() for a in line.split(",") if a.strip()]
            if not aliases:
                continue

            # The first alias is the group label (used for mapping consistency)
            group_label = aliases[0]

            for alias in aliases:
                pattern = re.compile(_build_pattern(alias), re.IGNORECASE)
                self._patterns.append((pattern, group_label))

    def load(self) -> None:
        pass

    def analyze(
        self,
        text: str,
        entities: list[str],
        nlp_artifacts: NlpArtifacts | None = None,
    ) -> list[RecognizerResult]:
        results = []
        for pattern, group_label in self._patterns:
            for match in pattern.finditer(text):
                result = RecognizerResult(
                    entity_type=self._entity_type,
                    start=match.start(),
                    end=match.end(),
                    score=0.95,
                )
                # Store the group label so the mapping manager can group
                # inflected forms (Aleksin, Aleksille) under one placeholder
                result.recognition_metadata = {
                    "base_form": group_label,
                }
                results.append(result)
        return results
