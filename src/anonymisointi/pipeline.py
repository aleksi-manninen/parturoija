"""Core pseudonymization pipeline."""

from __future__ import annotations

from pathlib import Path

from presidio_analyzer import RecognizerResult

from anonymisointi.engine import create_analyzer
from anonymisointi.mapping import MappingManager


# Default entity types to detect
DEFAULT_ENTITIES = [
    "PERSON",
    "ORG",
    "GPE",
    "LOC",
    "EMAIL_ADDRESS",
    "PHONE_NUMBER",
    "FI_SSN",
    "FI_PHONE",
    "FI_DATE",
    "URL",
    "DATE_TIME",
    "CUSTOM",
]


def anonymize(
    text: str,
    language: str = "fi",
    threshold: float = 0.4,
    entities: list[str] | None = None,
    deny_list_path: str | None = None,
    deny_list: list[str] | None = None,
    existing_mapping_path: str | None = None,
) -> tuple[str, MappingManager, list[RecognizerResult]]:
    """Pseudonymize text by detecting and replacing PII.

    Args:
        text: Input text to pseudonymize.
        language: Language code ("fi" or "en").
        threshold: Minimum confidence score for entity detection.
        entities: Entity types to detect. Defaults to DEFAULT_ENTITIES.
        deny_list_path: Path to custom deny list file.
        deny_list: List of terms to always redact.
        existing_mapping_path: Path to previous mapping file for consistency.

    Returns:
        Tuple of (pseudonymized_text, mapping_manager, detected_results).
    """
    if entities is None:
        entities = DEFAULT_ENTITIES

    # Determine which languages to load
    languages = [language]
    if language == "fi":
        languages = ["fi", "en"]  # Load both for mixed content
    elif language == "en":
        languages = ["en", "fi"]

    analyzer = create_analyzer(
        languages=languages,
        deny_list_path=deny_list_path,
        deny_list=deny_list,
    )

    # Detect entities
    results = analyzer.analyze(
        text=text,
        language=language,
        entities=entities,
        score_threshold=threshold,
    )

    # Sort by start position (needed for correct replacement)
    results = sorted(results, key=lambda r: r.start)

    # Resolve overlapping detections — keep highest-scoring for each span
    resolved = _resolve_overlaps(results)

    # Build mapping
    mapping = MappingManager(existing_mapping_path)

    pseudonymized_text = _replace_entities(text, resolved, mapping)

    return pseudonymized_text, mapping, results


def _resolve_overlaps(results: list[RecognizerResult]) -> list[RecognizerResult]:
    """Remove overlapping detections, keeping the highest-scoring one.

    When two entities overlap, the one with the higher score wins.
    On ties, the longer span wins (more specific detection).
    """
    if not results:
        return []

    # Sort by start, then by score descending
    sorted_results = sorted(results, key=lambda r: (r.start, -r.score))
    resolved = []
    last_end = -1

    for result in sorted_results:
        if result.start >= last_end:
            # No overlap with previously accepted entity
            resolved.append(result)
            last_end = result.end
        else:
            # Overlaps — check if this one has a higher score and is longer
            prev = resolved[-1]
            if result.score > prev.score and (result.end - result.start) >= (
                prev.end - prev.start
            ):
                resolved[-1] = result
                last_end = result.end
            # Otherwise skip this overlapping result

    return resolved


def _replace_entities(
    text: str,
    results: list[RecognizerResult],
    mapping: MappingManager,
) -> str:
    """Replace detected entities with consistent placeholders.

    Processes entities from end to start to preserve character offsets.
    """
    # Sort by start position descending for safe replacement
    sorted_results = sorted(results, key=lambda r: r.start, reverse=True)

    chars = list(text)
    for result in sorted_results:
        surface_form = text[result.start : result.end]
        # Use base form from deny list recognizer if available,
        # so inflected forms (Aleksin, Aleksille) share one placeholder
        base_form = None
        metadata = getattr(result, "recognition_metadata", None)
        if metadata:
            base_form = metadata.get("base_form")
        placeholder = mapping.get_placeholder(
            result.entity_type, base_form or surface_form
        )
        chars[result.start : result.end] = list(placeholder)

    return "".join(chars)


def anonymize_file(
    input_path: str | Path,
    output_path: str | Path | None = None,
    mapping_path: str | Path | None = None,
    **kwargs,
) -> tuple[Path, Path]:
    """Pseudonymize a text file and save results.

    Args:
        input_path: Path to input text file.
        output_path: Path for pseudonymized output. Defaults to <input>_pseudonymized.txt.
        mapping_path: Path for mapping JSON. Defaults to <input>_mapping.json.
        **kwargs: Additional arguments passed to anonymize().

    Returns:
        Tuple of (output_path, mapping_path).
    """
    input_path = Path(input_path)
    text = input_path.read_text(encoding="utf-8")

    if output_path is None:
        output_path = input_path.with_name(f"{input_path.stem}_pseudonymized.txt")
    else:
        output_path = Path(output_path)

    if mapping_path is None:
        mapping_path = input_path.with_name(f"{input_path.stem}_mapping.json")
    else:
        mapping_path = Path(mapping_path)

    pseudonymized_text, mapping, _results = anonymize(text, **kwargs)

    output_path.write_text(pseudonymized_text, encoding="utf-8")
    mapping.save(mapping_path)

    return output_path, mapping_path
