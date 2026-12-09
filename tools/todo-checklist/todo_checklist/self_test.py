#!/usr/bin/env python3
"""Standalone self-test for todo_checklist. No arguments, no network.

Builds its own sample CSV in a temporary folder, runs the helper's
functions on it, and exits 0 only when every check passes.
"""

import datetime
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import todo_checklist as tc  # noqa: E402

SAMPLE = (
    "task,due\n"
    "Pay electricity bill,2026-03-10\n"
    "Buy milk,\n"
    "Renew library book,2026-01-15\n"
    "Call dentist,not-a-date\n"
    "Water plants,2026-02-01\n"
)

failures = []


def check(name, condition):
    if condition:
        print("PASS: " + name)
    else:
        print("FAIL: " + name)
        failures.append(name)


def main():
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "tasks.csv")
        with open(path, "w", encoding="utf-8", newline="") as handle:
            handle.write(SAMPLE)

        tasks = tc.load_tasks(path)
        check("loads all five rows with names", len(tasks) == 5)
        check("valid date parsed",
              tasks[0]["due"] == datetime.date(2026, 3, 10))
        check("empty date becomes None", tasks[1]["due"] is None)
        check("malformed date becomes None", tasks[3]["due"] is None)

        ordered = tc.sort_tasks(tasks)
        names = [t["task"] for t in ordered]
        check("dated tasks sorted ascending",
              names[:3] == ["Renew library book", "Water plants",
                            "Pay electricity bill"])
        check("undated tasks come last",
              names[3:] == ["Buy milk", "Call dentist"])
        check("undated tasks keep input order",
              names[3:] == ["Buy milk", "Call dentist"])

        lines = tc.format_checklist(ordered)
        check("checklist has one line per task", len(lines) == 5)
        check("first line formatted",
              lines[0] == "[ ] Renew library book (due 2026-01-15)")
        check("undated line says no date",
              lines[3] == "[ ] Buy milk (due no date)")

        blank = os.path.join(tmp, "blank.csv")
        with open(blank, "w", encoding="utf-8", newline="") as handle:
            handle.write("task,due\n ,2026-01-01\nOnly task,\n")
        blank_tasks = tc.load_tasks(blank)
        check("rows with blank task name are skipped", len(blank_tasks) == 1)

    check("parse_due handles None", tc.parse_due(None) is None)

    if failures:
        print("\n" + str(len(failures)) + " check(s) failed.")
        return 1
    print("\nAll checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
