"""Loading, validating, and searching the PrimeScents note catalogue."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

DATA_FILE = Path(__file__).parent / "data" / "notes.json"


def load_notes() -> list[dict[str, Any]]:
    """Load notes from the bundled JSON file."""
    with DATA_FILE.open(encoding="utf-8") as file:
        notes = json.load(file)
    if not isinstance(notes, list):
        raise ValueError("The notes catalogue must contain a JSON list.")
    return notes


def search_notes(query: str, notes: list[dict[str, Any]] | None = None) -> list[dict[str, Any]]:
    """Search note names, families, descriptions, and character tags."""
    if not query.strip():
        return []
    catalogue = load_notes() if notes is None else notes
    term = query.casefold().strip()
    matches = []
    for note in catalogue:
        searchable = " ".join(
            [note.get("name", ""), note.get("family", ""), note.get("description", "")]
            + note.get("character", [])
        )
        if term in searchable.casefold():
            matches.append(note)
    return matches


def get_note(note_id: str, notes: list[dict[str, Any]] | None = None) -> dict[str, Any] | None:
    """Find a note by its stable ID."""
    catalogue = load_notes() if notes is None else notes
    for note in catalogue:
        if note.get("id", "").casefold() == note_id.casefold():
            return note
    return None


def list_families(notes: list[dict[str, Any]] | None = None) -> list[str]:
    """Return the unique fragrance families in alphabetical order."""
    catalogue = load_notes() if notes is None else notes
    return sorted({note["family"] for note in catalogue if note.get("family")})
