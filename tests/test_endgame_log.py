"""Tests for chess-endgame-log entry logic."""

from __future__ import annotations

import json
import sys
from datetime import date
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import endgame_log  # noqa: E402


def test_make_entry_requires_position(tmp_path):
    with pytest.raises(endgame_log.EntryError):
        endgame_log.make_entry("", "won", "", "2026-12-17")


def test_make_entry_requires_result():
    with pytest.raises(endgame_log.EntryError):
        endgame_log.make_entry("K + R vs K", "", "", "2026-12-17")


def test_make_entry_rejects_bad_review_date():
    with pytest.raises(endgame_log.EntryError):
        endgame_log.make_entry("K + R vs K", "won", "", "not-a-date")
    with pytest.raises(endgame_log.EntryError):
        endgame_log.make_entry("K + R vs K", "won", "", "2026-13-01")


def test_make_entry_accepts_valid_entry():
    entry = endgame_log.make_entry("K + R vs K", "won", "bridge with the rook", "2026-12-17")
    assert entry["position"] == "K + R vs K"
    assert entry["result"] == "won"
    assert entry["notes"] == "bridge with the rook"
    assert entry["review_date"] == "2026-12-17"
    assert entry["created_at"] == date.today().isoformat()
    assert entry["id"] is None


def test_add_entry_persists_and_assigns_ids(tmp_path):
    storage = tmp_path / "log.json"
    first = endgame_log.add_entry(str(storage), "Lucena", "won", "", "2026-12-17")
    second = endgame_log.add_entry(str(storage), "Philidor", "draw", "hold the rank", "2026-12-20")
    assert first["id"] == 1
    assert second["id"] == 2
    data = json.loads(storage.read_text())
    assert len(data) == 2
    assert data[0]["position"] == "Lucena"


def test_add_entry_rejects_invalid(tmp_path):
    storage = tmp_path / "log.json"
    with pytest.raises(endgame_log.EntryError):
        endgame_log.add_entry(str(storage), "", "won", "", "2026-12-17")
    assert not storage.exists()


def test_load_entries_missing_file_returns_empty(tmp_path):
    missing = tmp_path / "does-not-exist.json"
    assert endgame_log.load_entries(str(missing)) == []


def test_due_for_review_filters_by_date():
    entries = [
        {"id": 1, "review_date": "2026-12-01"},
        {"id": 2, "review_date": "2026-12-25"},
        {"id": 3, "review_date": "2027-01-10"},
    ]
    due = endgame_log.due_for_review(entries, as_of="2026-12-25")
    assert [entry["id"] for entry in due] == [1, 2]


def test_export_entries_writes_json(tmp_path):
    storage = tmp_path / "log.json"
    endgame_log.add_entry(str(storage), "Lucena", "won", "", "2026-12-17")
    output = tmp_path / "export.json"
    endgame_log.export_entries(str(storage), str(output))
    data = json.loads(output.read_text())
    assert len(data) == 1
    assert data[0]["position"] == "Lucena"
