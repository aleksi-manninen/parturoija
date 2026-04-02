"""URL and domain recognizer."""

from presidio_analyzer import PatternRecognizer, Pattern


class URLRecognizer(PatternRecognizer):
    """Recognizes URLs and domain names."""

    ENTITY_TYPE = "URL"

    def __init__(self):
        patterns = [
            Pattern(
                name="url_full",
                regex=r"https?://[^\s<>\"']+",
                score=0.9,
            ),
            Pattern(
                name="url_www",
                regex=r"\bwww\.[a-zA-Z0-9][-a-zA-Z0-9]*\.[a-zA-Z]{2,}[^\s<>\"']*",
                score=0.8,
            ),
        ]
        super().__init__(
            supported_entity=self.ENTITY_TYPE,
            patterns=patterns,
            supported_language="fi",
            name="URL Recognizer",
        )
