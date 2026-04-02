"""Tests for the CLI interface."""

import pytest
from click.testing import CliRunner

from anonymisointi.cli import main


@pytest.mark.slow
class TestCLI:
    def test_version(self):
        runner = CliRunner()
        result = runner.invoke(main, ["--version"])
        assert result.exit_code == 0
        assert "0.1.0" in result.output

    def test_no_args_shows_error(self):
        runner = CliRunner()
        result = runner.invoke(main, [])
        assert result.exit_code == 1
        assert "INPUT_FILE" in result.output

    def test_dry_run(self, fi_transcript_path):
        runner = CliRunner()
        result = runner.invoke(main, [str(fi_transcript_path), "--dry-run"])
        assert result.exit_code == 0
        assert "entities" in result.output.lower() or "Found" in result.output

    def test_anonymize_file(self, fi_transcript_path, tmp_path):
        output = tmp_path / "out.txt"
        mapping = tmp_path / "map.json"
        runner = CliRunner()
        result = runner.invoke(
            main,
            [
                str(fi_transcript_path),
                "-o",
                str(output),
                "--save-mapping",
                str(mapping),
            ],
        )
        assert result.exit_code == 0
        assert output.exists()
        assert mapping.exists()
