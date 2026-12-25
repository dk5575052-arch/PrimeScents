"""Command-line interface for PrimeScents."""

import argparse

from primescents import __version__
from primescents.catalog import get_note, list_families, load_notes, search_notes


def main() -> int:
    parser = argparse.ArgumentParser(
        prog="primescents",
        description="Explore fragrance notes and families.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    commands = parser.add_subparsers(dest="command", required=True)

    commands.add_parser("list", help="List all fragrance notes")
    commands.add_parser("families", help="List fragrance families")

    search_parser = commands.add_parser("search", help="Search notes")
    search_parser.add_argument("query", help="Text to search for")

    show_parser = commands.add_parser("show", help="Show one note")
    show_parser.add_argument("note_id", help="Note ID, for example bergamot")

    args = parser.parse_args()

    if args.command == "list":
        for note in load_notes():
            print(f'{note["id"]:<14} {note["name"]} ({note["family"]})')
        return 0

    if args.command == "families":
        for family in list_families():
            print(family)
        return 0

    if args.command == "search":
        results = search_notes(args.query)
        if not results:
            print("No matching notes found.")
            return 0
        for note in results:
            print(f'{note["name"]} [{note["family"]}]')
            print(f'  {note["description"]}')
        return 0

    if args.command == "show":
        note = get_note(args.note_id)
        if note is None:
            print(f'No note found with ID "{args.note_id}".')
            return 1
        print(f'{note["name"]} ({note["family"]})')
        print(note["description"])
        print("Character: " + ", ".join(note.get("character", [])))
        return 0

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
