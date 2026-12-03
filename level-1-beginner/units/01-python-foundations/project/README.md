# Unit 01 Project , Expense Tracker CLI

## Goal

Build a dependency-free command-line expense tracker that reads and writes a CSV ledger, supports adding, listing, and summarizing expenses, and handles bad input gracefully. The design constraint that matters most: pure logic (parsing, totaling, summarizing) must live in functions that never touch the terminal or the filesystem, so they can be unit-tested in isolation.

## Dataset

You generate your own data , no internet, no downloads. Ship a committed `sample_expenses.csv` with at least 10 rows and columns `date,category,description,amount` (ISO dates, positive amounts). The tracker must also create an empty ledger with the header row if the file does not exist yet.

## Requirements

- [ ] Pure functions separated from I/O: `load_expenses(path)`, `save_expenses(path, rows)`, `add_expense(rows, expense)`, `summarize(rows)`
- [ ] CSV read/write with the standard library `csv` module (no pandas, no third-party packages)
- [ ] CLI with `argparse` subcommands: `add`, `list`, `summary` (plus `--file` to point at a ledger)
- [ ] `summary` prints the total spend, per-category totals, and the single largest expense
- [ ] Graceful error handling: missing file, malformed rows (wrong column count, non-numeric amount), invalid dates and negative amounts raise/handle `ValueError` with clear messages
- [ ] Works on Python 3.10+ standard library only
- [ ] Includes `sample_expenses.csv` with 10+ rows
- [ ] A self-test path proves the pure functions work: `python expense_tracker.py --selftest` (or doctests) with no network and no manual input

## Deliverables

- `expense_tracker.py` , the CLI and its pure functions
- `sample_expenses.csv` , at least 10 rows of sample data
- A short usage note (README section or module-level comment) with three example invocations and their expected output

## Rubric

| Criterion | Points |
| --- | --- |
| Correct add / list / summary behavior via the CLI | 30 |
| CSV read/write correctness (header handling, file creation, `newline=""`) | 20 |
| Error handling and input validation (missing file, malformed rows, bad amounts) | 20 |
| Testable design (pure functions, no hidden globals, `--selftest` works) | 15 |
| Code quality (PEP 8, clear names, helpful comments, ruff-clean) | 15 |
| **Total** | **100** |

Pass threshold: **70 / 100**.
