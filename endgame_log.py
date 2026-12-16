"""chess-endgame-log: a local-first CLI for logging chess endgame practice.

Entries store a position, result, notes, and review date in a local JSON
file. No accounts, no network, no game assets.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from datetime import date, datetime
from typing import Any

DEFAULT_STORAGE = "endgame_log.json"


class EntryError(ValueError):
    """Raised when an entry or storage file is invalid."""


def new_entry_id(entries: list[dict[str, Any]]) -> int:
    if not entries:
        return 1
    return max(int(entry.get("id", 0)) for entry in entries) + 1


def validate_review_date(value: str) -> str:
    try:
        datetime.strptime(value, "%Y-%m-%d")
    except ValueError as exc:
        raise EntryError(f"invalid review date '{value}': use YYYY-MM-DD") from exc
    return value


def make_entry(position: str, result: str, notes: str, review_date: str) -> dict[str, Any]:
    position = position.strip()
    result = result.strip()
    notes = notes.strip()
    if not position:
        raise EntryError("position is required")
    if not result:
        raise EntryError("result is required")
    validate_review_date(review_date)
    return {
        "id": None,
        "position": position,
        "result": result,
        "notes": notes,
        "review_date": review_date,
        "created_at": date.today().isoformat(),
    }


def load_entries(path: str) -> list[dict[str, Any]]:
    if not os.path.exists(path):
        return []
    with open(path, "r", encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data, list):
        raise EntryError(f"storage file '{path}' does not contain a JSON list")
    return data


def save_entries(path: str, entries: list[dict[str, Any]]) -> None:
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(entries, handle, indent=2, ensure_ascii=False)
        handle.write("\n")


def add_entry(path: str, position: str, result: str, notes: str, review_date: str) -> dict[str, Any]:
    entries = load_entries(path)
    entry = make_entry(position, result, notes, review_date)
    entry["id"] = new_entry_id(entries)
    entries.append(entry)
    save_entries(path, entries)
    return entry


def due_for_review(
    entries: list[dict[str, Any]], as_of: str | None = None
) -> list[dict[str, Any]]:
    today = as_of or date.today().isoformat()
    return [entry for entry in entries if entry.get("review_date", "") <= today]


def export_entries(path: str, output: str) -> list[dict[str, Any]]:
    entries = load_entries(path)
    with open(output, "w", encoding="utf-8") as handle:
        json.dump(entries, handle, indent=2, ensure_ascii=False)
        handle.write("\n")
    return entries


def format_entry(entry: dict[str, Any]) -> str:
    lines = [f"{entry['id']}. [{entry['review_date']}] {entry['position']} -> {entry['result']}"]
    if entry.get("notes"):
        lines.append(f"     notes: {entry['notes']}")
    lines.append(f"     created: {entry.get('created_at', '-')}")
    return "\n".join(lines)


def cmd_add(args: argparse.Namespace) -> int:
    try:
        entry = add_entry(
            args.storage, args.position, args.result, args.notes, args.review_date
        )
    except EntryError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"Added entry {entry['id']}: {entry['position']}")
    return 0


def cmd_list(args: argparse.Namespace) -> int:
    try:
        entries = load_entries(args.storage)
    except EntryError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    if not entries:
        print("No entries yet.")
        return 0
    for entry in entries:
        print(format_entry(entry))
        print()
    return 0


def cmd_review(args: argparse.Namespace) -> int:
    try:
        entries = due_for_review(load_entries(args.storage), args.as_of)
    except EntryError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    if not entries:
        print("No entries due for review.")
        return 0
    for entry in entries:
        print(format_entry(entry))
        print()
    return 0


def cmd_export(args: argparse.Namespace) -> int:
    try:
        entries = export_entries(args.storage, args.output)
    except (EntryError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"Exported {len(entries)} entries to {args.output}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="chess-endgame-log",
        description="Log chess endgame practice to a local JSON file.",
    )
    parser.add_argument(
        "--storage",
        default=DEFAULT_STORAGE,
        help=f"path to the JSON storage file (default: {DEFAULT_STORAGE})",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_add = sub.add_parser("add", help="add a practice entry")
    p_add.add_argument("--position", required=True, help="position description or FEN")
    p_add.add_argument("--result", required=True, help="result of the practice (e.g. won, needs work)")
    p_add.add_argument("--notes", default="", help="free-form notes")
    p_add.add_argument("--review-date", required=True, help="review date in YYYY-MM-DD format")
    p_add.set_defaults(func=cmd_add)

    p_list = sub.add_parser("list", help="list all entries")
    p_list.set_defaults(func=cmd_list)

    p_review = sub.add_parser("review", help="list entries due for review")
    p_review.add_argument(
        "--as-of",
        default=None,
        help="check due dates against this date (YYYY-MM-DD); defaults to today",
    )
    p_review.set_defaults(func=cmd_review)

    p_export = sub.add_parser("export", help="export entries to a JSON file")
    p_export.add_argument("--output", required=True, help="export destination path")
    p_export.set_defaults(func=cmd_export)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return args.func(args)
    except EntryError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
