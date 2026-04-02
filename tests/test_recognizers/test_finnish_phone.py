"""Tests for Finnish phone number recognizer."""

import pytest

from anonymisointi.recognizers.finnish_phone import FinnishPhoneRecognizer


class TestFinnishPhoneRecognizer:
    @pytest.fixture
    def recognizer(self):
        return FinnishPhoneRecognizer()

    def test_mobile_with_spaces(self, recognizer):
        text = "Soita numeroon 040 123 4567 niin sovitaan."
        results = recognizer.analyze(text, ["FI_PHONE"])
        assert len(results) >= 1

    def test_mobile_with_dash(self, recognizer):
        text = "Numero on 050-1234567."
        results = recognizer.analyze(text, ["FI_PHONE"])
        assert len(results) >= 1

    def test_international_format(self, recognizer):
        text = "Tavoitat minut numerosta +358 50 987 6543."
        results = recognizer.analyze(text, ["FI_PHONE"])
        assert len(results) >= 1

    def test_landline(self, recognizer):
        text = "Toimiston numero on 09 1234 5678."
        results = recognizer.analyze(text, ["FI_PHONE"])
        assert len(results) >= 1

    def test_no_false_positive(self, recognizer):
        text = "Vuonna 2024 tehtiin 150 haastattelua."
        results = recognizer.analyze(text, ["FI_PHONE"])
        assert len(results) == 0
