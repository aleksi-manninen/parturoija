"""Shared test fixtures."""

from pathlib import Path

import pytest


FIXTURES_DIR = Path(__file__).parent / "fixtures"


@pytest.fixture
def fi_transcript():
    return (FIXTURES_DIR / "sample_transcript_fi.txt").read_text(encoding="utf-8")


@pytest.fixture
def en_transcript():
    return (FIXTURES_DIR / "sample_transcript_en.txt").read_text(encoding="utf-8")


@pytest.fixture
def mixed_transcript():
    return (FIXTURES_DIR / "sample_mixed.txt").read_text(encoding="utf-8")


@pytest.fixture
def fi_transcript_path():
    return FIXTURES_DIR / "sample_transcript_fi.txt"


@pytest.fixture
def tmp_deny_list(tmp_path):
    """Create a temporary deny list file."""
    deny_file = tmp_path / "deny_list.txt"
    deny_file.write_text("Aurora\nTarmo\nProject Phoenix\n", encoding="utf-8")
    return deny_file
