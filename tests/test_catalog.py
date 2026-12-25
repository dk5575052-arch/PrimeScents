"""Tests for the PrimeScents catalogue."""

import unittest

from primescents.catalog import get_note, list_families, load_notes, search_notes


class CatalogueTests(unittest.TestCase):
    def setUp(self):
        self.notes = load_notes()

    def test_catalogue_has_entries(self):
        self.assertGreaterEqual(len(self.notes), 10)

    def test_search_finds_name_case_insensitively(self):
        results = search_notes("ROSE", self.notes)
        self.assertEqual([item["id"] for item in results], ["rose"])

    def test_search_finds_family(self):
        results = search_notes("citrus", self.notes)
        self.assertGreaterEqual(len(results), 2)

    def test_blank_search_returns_no_results(self):
        self.assertEqual(search_notes("   ", self.notes), [])

    def test_get_note_returns_matching_note(self):
        self.assertEqual(get_note("bergamot", self.notes)["name"], "Bergamot")

    def test_get_note_returns_none_for_unknown_id(self):
        self.assertIsNone(get_note("not-a-real-note", self.notes))

    def test_families_are_sorted_and_unique(self):
        families = list_families(self.notes)
        self.assertEqual(families, sorted(set(families)))


if __name__ == "__main__":
    unittest.main()
