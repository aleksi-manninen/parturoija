"""Finnish date format recognizer."""

from presidio_analyzer import PatternRecognizer, Pattern


# Finnish month names and their partitive forms
_MONTHS = (
    "tammikuu|tammikuuta|tammikuun|"
    "helmikuu|helmikuuta|helmikuun|"
    "maaliskuu|maaliskuuta|maaliskuun|"
    "huhtikuu|huhtikuuta|huhtikuun|"
    "toukokuu|toukokuuta|toukokuun|"
    "kesäkuu|kesäkuuta|kesäkuun|"
    "heinäkuu|heinäkuuta|heinäkuun|"
    "elokuu|elokuuta|elokuun|"
    "syyskuu|syyskuuta|syyskuun|"
    "lokakuu|lokakuuta|lokakuun|"
    "marraskuu|marraskuuta|marraskuun|"
    "joulukuu|joulukuuta|joulukuun"
)


class FinnishDateRecognizer(PatternRecognizer):
    """Recognizes Finnish date formats.

    Formats:
    - Numeric: 1.1.2024, 01.01.2024, 1.1.24
    - Named: 1. tammikuuta 2024, tammikuu 2024
    """

    ENTITY_TYPE = "FI_DATE"

    def __init__(self):
        patterns = [
            # Numeric: 1.1.2024 or 01.01.2024 or 1.1.24
            Pattern(
                name="fi_date_numeric",
                regex=r"\b\d{1,2}\.\d{1,2}\.\d{2,4}\b",
                score=0.6,
            ),
            # Day + month name + year: 1. tammikuuta 2024
            Pattern(
                name="fi_date_named_full",
                regex=rf"\b\d{{1,2}}\.?\s*(?:{_MONTHS})\s+\d{{4}}\b",
                score=0.85,
            ),
            # Month name + year: tammikuu 2024
            Pattern(
                name="fi_date_month_year",
                regex=rf"\b(?:{_MONTHS})\s+\d{{4}}\b",
                score=0.7,
            ),
            # Day + month name (no year): 1. tammikuuta
            Pattern(
                name="fi_date_day_month",
                regex=rf"\b\d{{1,2}}\.?\s*(?:{_MONTHS})\b",
                score=0.5,
            ),
        ]
        super().__init__(
            supported_entity=self.ENTITY_TYPE,
            patterns=patterns,
            supported_language="fi",
            name="Finnish Date Recognizer",
        )
