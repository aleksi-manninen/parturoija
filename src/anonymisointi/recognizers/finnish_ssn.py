"""Finnish Social Security Number (henkilötunnus) recognizer."""

from presidio_analyzer import PatternRecognizer, Pattern


# Checksum characters for Finnish SSN validation
_CHECKSUM_CHARS = "0123456789ABCDEFHJKLMNPRSTUVWXY"

# Valid century separators
_CENTURY_SEPARATORS = "+-ABCDEFYXWVU"


def _validate_ssn(ssn: str) -> bool:
    """Validate Finnish SSN checksum."""
    if len(ssn) != 11:
        return False
    try:
        digits = ssn[:6] + ssn[7:10]
        remainder = int(digits) % 31
        return ssn[10] == _CHECKSUM_CHARS[remainder]
    except (ValueError, IndexError):
        return False


class FinnishSSNRecognizer(PatternRecognizer):
    """Recognizes Finnish personal identity codes (henkilötunnus).

    Format: DDMMYY[century_separator]NNN[checksum]
    Example: 131052-308T
    """

    ENTITY_TYPE = "FI_SSN"

    def __init__(self):
        patterns = [
            Pattern(
                name="finnish_ssn",
                regex=rf"\b\d{{6}}[{_CENTURY_SEPARATORS}]\d{{3}}[0-9A-FHJK-NPR-Y]\b",
                score=0.7,
            ),
        ]
        super().__init__(
            supported_entity=self.ENTITY_TYPE,
            patterns=patterns,
            supported_language="fi",
            name="Finnish SSN Recognizer",
        )

    def validate_result(self, pattern_text: str) -> bool | None:
        """Validate the SSN checksum to reduce false positives."""
        return _validate_ssn(pattern_text)
