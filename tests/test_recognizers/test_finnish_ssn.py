"""Tests for Finnish SSN recognizer."""


from anonymisointi.recognizers.finnish_ssn import FinnishSSNRecognizer, _validate_ssn


class TestSSNValidation:
    def test_valid_ssn(self):
        # 131052-308T is a commonly used test SSN
        assert _validate_ssn("131052-308T") is True

    def test_invalid_checksum(self):
        assert _validate_ssn("131052-308X") is False

    def test_wrong_length(self):
        assert _validate_ssn("12345") is False

    def test_new_century_separator(self):
        # A-separator (2000s birth)
        # 010100A123 -> digits = 010100123 -> 10100123 % 31
        digits = "010100123"
        remainder = int(digits) % 31
        checksum = "0123456789ABCDEFHJKLMNPRSTUVWXY"[remainder]
        ssn = f"010100A123{checksum}"
        assert _validate_ssn(ssn) is True


class TestSSNRecognizer:
    def test_detects_ssn_in_text(self):
        recognizer = FinnishSSNRecognizer()
        text = "Henkilötunnus on 131052-308T ja se pitää suojata."
        results = recognizer.analyze(text, ["FI_SSN"])
        assert len(results) >= 1
        found = text[results[0].start : results[0].end]
        assert found == "131052-308T"

    def test_no_false_positive_on_random_numbers(self):
        recognizer = FinnishSSNRecognizer()
        text = "Budjetti on 150000 euroa ja projekti kestää 12 kuukautta."
        results = recognizer.analyze(text, ["FI_SSN"])
        assert len(results) == 0
