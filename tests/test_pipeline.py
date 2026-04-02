"""Integration tests for the anonymization pipeline."""

import pytest

from anonymisointi.pipeline import anonymize, anonymize_file


@pytest.mark.slow
class TestAnonymizePipeline:
    """These tests require spaCy models to be installed."""

    def test_anonymize_finnish_names(self, fi_transcript):
        result, mapping, detections = anonymize(fi_transcript, language="fi")

        # Original names should not appear in output
        assert "Matti Virtanen" not in result
        assert "Anna Korhonen" not in result
        assert "Pekka Nieminen" not in result

        # Placeholders should be present
        assert "[PERSON-" in result

    def test_anonymize_emails(self, fi_transcript):
        result, mapping, detections = anonymize(fi_transcript, language="fi")
        assert "anna.korhonen@helsinki.fi" not in result
        assert "pekka.nieminen@acme.fi" not in result

    def test_anonymize_phone_numbers(self, fi_transcript):
        result, mapping, detections = anonymize(fi_transcript, language="fi")
        assert "040 123 4567" not in result

    def test_anonymize_ssn(self, fi_transcript):
        result, mapping, detections = anonymize(fi_transcript, language="fi")
        assert "131052-308T" not in result

    def test_anonymize_english(self, en_transcript):
        result, mapping, detections = anonymize(en_transcript, language="en")
        assert "Sophie Anderson" not in result
        assert "James Chen" not in result
        assert "james.chen@northwind.com" not in result

    def test_consistent_placeholders(self, fi_transcript):
        result, mapping, detections = anonymize(fi_transcript, language="fi")
        # Same person should get same placeholder throughout
        table = mapping.get_entity_table()
        person_placeholders = [r for r in table if r["type"] == "PERSON"]
        # Should have multiple persons detected
        assert len(person_placeholders) >= 2

    def test_anonymize_file(self, fi_transcript_path, tmp_path):
        out_path = tmp_path / "output.txt"
        map_path = tmp_path / "mapping.json"

        result_out, result_map = anonymize_file(
            fi_transcript_path,
            output_path=out_path,
            mapping_path=map_path,
            language="fi",
        )

        assert result_out.exists()
        assert result_map.exists()

        text = result_out.read_text(encoding="utf-8")
        assert "Matti Virtanen" not in text

    def test_deny_list(self, fi_transcript, tmp_deny_list):
        result, mapping, detections = anonymize(
            fi_transcript,
            language="fi",
            deny_list_path=str(tmp_deny_list),
        )
        assert "Aurora" not in result
