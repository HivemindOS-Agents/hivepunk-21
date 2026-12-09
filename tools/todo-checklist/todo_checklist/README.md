# todo_checklist

An everyday-task helper. It reads a list of tasks from a CSV file, sorts them by due date, and prints a checklist.

## Usage

~~~
python todo_checklist.py tasks.csv
~~~

Input file format (CSV with a header row):

~~~
task,due
Pay electricity bill,2026-03-10
Buy milk,
Renew library book,2026-01-15
~~~

Output:

~~~
[ ] Renew library book (due 2026-01-15)
[ ] Pay electricity bill (due 2026-03-10)
[ ] Buy milk (due no date)
~~~

Rules:
- Dates must be YYYY-MM-DD.
- A missing or malformed date is treated as undated and listed after dated tasks.
- Rows with a blank task name are skipped.

## Self-test

~~~
python self_test.py
~~~

No arguments and no network. It builds its own sample data in a temporary folder and exits 0 only if every check passes.

## What is untested

- The helper and self-test have not been run by the author; HivemindOS runs self_test.py after each commit and records the result in SELFTEST_OUTPUT.md.
- Only CSV input is supported.
- No handling of time-of-day, time zones, recurring tasks or non-ISO date formats.
