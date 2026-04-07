"""Presidio engine setup with spaCy NER backends."""

from __future__ import annotations

from presidio_analyzer import AnalyzerEngine
from presidio_analyzer.nlp_engine import NlpEngineProvider

from anonymisointi.recognizers import (
    FinnishSSNRecognizer,
    FinnishPhoneRecognizer,
    FinnishDateRecognizer,
    URLRecognizer,
    CustomDenyListRecognizer,
)


def _best_available_model(*candidates: str) -> str:
    """Return the first spaCy model that is installed."""
    import spacy.util

    for name in candidates:
        if spacy.util.is_package(name):
            return name
    return candidates[-1]


def create_analyzer(
    languages: list[str] | None = None,
    deny_list_path: str | None = None,
    deny_list: list[str] | None = None,
) -> AnalyzerEngine:
    """Create a Presidio AnalyzerEngine with Finnish + English spaCy models.

    Args:
        languages: Languages to support. Defaults to ["fi", "en"].
        deny_list_path: Path to a deny list file (one term per line).
        deny_list: List of terms to always redact.

    Returns:
        Configured AnalyzerEngine.
    """
    if languages is None:
        languages = ["fi", "en"]

    models = []
    if "fi" in languages:
        # Use large model if available, fall back to small
        fi_model = _best_available_model("fi_core_news_lg", "fi_core_news_sm")
        models.append({"lang_code": "fi", "model_name": fi_model})
    if "en" in languages:
        models.append({"lang_code": "en", "model_name": "en_core_web_sm"})

    configuration = {
        "nlp_engine_name": "spacy",
        "models": models,
    }

    provider = NlpEngineProvider(nlp_configuration=configuration)
    nlp_engine = provider.create_engine()

    analyzer = AnalyzerEngine(
        nlp_engine=nlp_engine,
        supported_languages=languages,
    )

    # Register custom Finnish recognizers
    if "fi" in languages:
        analyzer.registry.add_recognizer(FinnishSSNRecognizer())
        analyzer.registry.add_recognizer(FinnishPhoneRecognizer())
        analyzer.registry.add_recognizer(FinnishDateRecognizer())
        analyzer.registry.add_recognizer(URLRecognizer())

    # Register custom deny list if provided
    if deny_list_path or deny_list:
        for lang in languages:
            analyzer.registry.add_recognizer(
                CustomDenyListRecognizer(
                    deny_list_path=deny_list_path,
                    deny_list=deny_list,
                    language=lang,
                )
            )

    return analyzer
