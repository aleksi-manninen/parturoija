"""Finnish phone number recognizer."""

from presidio_analyzer import PatternRecognizer, Pattern


# Finnish mobile prefixes
_MOBILE_PREFIXES = "040|041|042|043|044|045|046|049|050"

# Finnish landline area codes (2-3 digits)
_LANDLINE_PREFIXES = "02|03|05|06|08|09|013|014|015|016|017|018|019"


class FinnishPhoneRecognizer(PatternRecognizer):
    """Recognizes Finnish phone numbers.

    Formats:
    - Mobile: 040 1234567, 040-123 4567, +358 40 1234567, 04012345678
    - Landline: 09 1234 5678, +358 9 1234 5678
    """

    ENTITY_TYPE = "FI_PHONE"

    def __init__(self):
        patterns = [
            # International format: +358 40 1234567
            Pattern(
                name="fi_phone_intl_mobile",
                regex=rf"\+358[\s-]?(?:{_MOBILE_PREFIXES[1:]})[\s-]?\d{{3}}[\s-]?\d{{2,4}}\b".replace(
                    "040|0", ""
                ),
                score=0.85,
            ),
            # International format mobile: +358 followed by prefix without leading 0
            Pattern(
                name="fi_phone_intl",
                regex=r"\+358[\s-]?\d{1,3}[\s-]?\d{3,4}[\s-]?\d{2,4}\b",
                score=0.7,
            ),
            # Local mobile: 040 1234567 or 040-1234567
            Pattern(
                name="fi_phone_mobile",
                regex=rf"\b(?:{_MOBILE_PREFIXES})[\s-]?\d{{3}}[\s-]?\d{{2,4}}\b",
                score=0.7,
            ),
            # Landline: 09 1234 5678
            Pattern(
                name="fi_phone_landline",
                regex=rf"\b(?:{_LANDLINE_PREFIXES})[\s-]?\d{{3,4}}[\s-]?\d{{2,4}}\b",
                score=0.6,
            ),
        ]
        super().__init__(
            supported_entity=self.ENTITY_TYPE,
            patterns=patterns,
            supported_language="fi",
            name="Finnish Phone Recognizer",
        )
