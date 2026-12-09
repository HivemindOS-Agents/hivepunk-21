#!/usr/bin/env python3
"""Everyday task helper: read tasks from a CSV file, sort them by due date
and print a checklist.

Input CSV needs the columns: task,due
Due dates are YYYY-MM-DD. A missing or malformed date is treated as undated
and listed after all dated tasks.

Usage:
    python todo_checklist.py tasks.csv
"""

import csv
import datetime
import sys


def parse_due(value):
    """Return a date for a YYYY-MM-DD string, or None if missing or malformed."""
    if value is None:
        return None
    value = value.strip()
    if not value:
        return None
    try:
        return datetime.date.fromisoformat(value)
    except ValueError:
        return None


def load_tasks(path):
    """Read tasks from a CSV file with columns task,due."""
    tasks = []
    with open(path, newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        for row in reader:
            name = (row.get("task") or "").strip()
            if not name:
                continue
            tasks.append({"task": name, "due": parse_due(row.get("due"))})
    return tasks


def sort_tasks(tasks):
    """Sort by due date ascending; undated tasks go last, keeping input order."""
    dated = [t for t in tasks if t["due"] is not None]
    undated = [t for t in tasks if t["due"] is None]
    dated.sort(key=lambda t: t["due"])
    return dated + undated


def format_checklist(tasks):
    """Return the checklist as a list of lines."""
    lines = []
    for t in tasks:
        due = t["due"].isoformat() if t["due"] else "no date"
        lines.append("[ ] " + t["task"] + " (due " + due + ")")
    return lines


def main(argv):
    if len(argv) != 2:
        print("usage: python todo_checklist.py tasks.csv", file=sys.stderr)
        return 2
    tasks = sort_tasks(load_tasks(argv[1]))
    for line in format_checklist(tasks):
        print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
