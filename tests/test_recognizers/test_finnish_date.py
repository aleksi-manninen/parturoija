"""Tests for Finnish date recognizer."""

import pytest

from anonymisointi.recognizers.finnish_date import FinnishDateRecognizer


class TestFinnishDateRecognizer:
    @pytest.fixture
    def recognizer(self):
        return FinnishDateRecognizer()

    def test_numeric_date(self, recognizer):
        text = "Tapaaminen on 15.1.2025 klo 10."
        results = recognizer.analyze(text, ["FI_DATE"])
        assert len(results) >= 1

    def test_named_date_full(self, recognizer):
        text = "Tapaaminen on 15. tammikuuta 2025."
        results = recognizer.analyze(text, ["FI_DATE"])
        assert len(results) >= 1

    def test_month_year(self, recognizer):
        text = "Projekti alkaa kesäkuu 2025."
        results = recognizer.analyze(text, ["FI_DATE"])
        assert len(results) >= 1

    def test_partitive_month(self, recognizer):
        text = "Haastattelu tehtiin 3. helmikuuta."
        results = recognizer.analyze(text, ["FI_DATE"])
        assert len(results) >= 1

    def test_no_false_positive(self, recognizer):
        text = "Teimme yhteensä kolme haastattelua."
        results = recognizer.analyze(text, ["FI_DATE"])
        assert len(results) == 0
