# Unit 01 — Python Foundations

**Level 1 · Unit 01 · Est. 8 h · Prerequisites: none**

## Overview

Python is the working language of machine learning, and every later unit in this curriculum assumes you can read and write idiomatic Python. This unit builds that foundation: core types and control flow, functions and scope, comprehensions, modules, exceptions, file I/O with CSV and JSON, and the basics of object-oriented programming. You will also build the habits that keep code healthy — virtual environments and linting with ruff — before any data library is introduced. Everything here uses only the standard library, so nothing can break while you learn.

## Learning objectives

- Declare variables and reason about Python's core types (int, float, str, bool, list, tuple, set, dict)
- Write functions with positional, keyword, and default arguments, and explain local vs global scope (LEGB)
- Use list and dict comprehensions to transform collections without explicit loops
- Handle errors deliberately with try / except / else / finally and raise
- Read and write CSV and JSON data using the standard library csv and json modules
- Define classes with `__init__`, instance and class attributes, methods, and `__repr__`
- Set up virtual environments and keep code PEP 8-clean with ruff

## Theory

Python is dynamically typed: a name is a label bound to an object, and the type lives on the object.

```python
x = 41                # int
x = x / 2             # float: 20.5
name = "Ada"          # str, immutable sequence
grades = [90, 84.5]   # list - ordered, mutable
point = (3, 4)        # tuple - immutable
tags = {"ml", "py"}   # set - unique members
scores = {"ada": 90}  # dict - key -> value
```

Strings are built with f-strings: `f"{name} scored {score:.1f}"` formats numbers inline.

Control flow uses `if / elif / else`, `for item in iterable`, and `while`, plus `range(n)` for indexed loops. Functions (`def`) take positional, keyword, and default arguments, plus `*args` / `**kwargs`; names resolve through the LEGB rule (Local, Enclosing, Global, Builtins). Beware the mutable-default trap: `def add(x, items=[])` shares one list across all calls.

```python
squares = [n * n for n in range(5)]            # list comprehension
lengths = {w: len(w) for w in ["ml", "ai"]}    # dict comprehension
evens = (n for n in range(10) if n % 2 == 0)   # generator expression, lazy
```

Modules: `import math` or `from collections import Counter`; your own `.py` files are importable modules. Errors are values you control: `raise ValueError("bad input")` fails loudly, and `try / except / else / finally` handles expected failures — `else` runs only when nothing failed, `finally` always runs. File I/O prefers `with open(path, newline="") as f:`; the `csv` module gives `DictReader`/`DictWriter` (rows keyed by the header) and `json.dumps`/`json.loads` convert between Python objects and JSON strings. Classes bundle state and behavior: `__init__` sets instance attributes, class attributes are shared by all instances, methods receive `self`. Finally, always work inside a virtual environment (`python -m venv .venv`) and let `ruff check` and `ruff format` enforce PEP 8 so reviews focus on logic, not style.

## Lab walkthrough

1. **Setup** — run the imports cell: standard-library modules plus the course-wide seeds (`np.random.seed(42)` and `random.seed(42)`).
2. **String statistics** — `Counter` plus comprehensions compute character and word stats; observe f-string formatting and `most_common`.
3. **Student class** — build a class with score validation, method chaining, `__repr__`, and sort a leaderboard by average.
4. **CSV parsing** — `csv.DictReader` over an in-memory `io.StringIO` buffer (CI-safe stand-in for a real file); compute totals per item.
5. **JSON round-trip** — serialize the student data with `json.dumps`, parse it back with `json.loads`, and assert equality.
6. **Error handling** — `try / except / else / finally` across three divide cases, plus a `ValueError` raised by the `Student` validator.
7. **Wrap-up** — the final cell ties each exercise back to the theory above.

## Tools

| Tool | Why it is used here |
| --- | --- |
| Python 3.10+ stdlib (csv, json, io, collections) | The whole lab runs with zero third-party dependencies |
| Jupyter Notebook | Cell-by-cell execution with immediate feedback |
| venv / uv | Isolated per-project environments for the mini project |
| ruff | PEP 8 linting and formatting |

## Video lessons

| Lesson | Channel | Link / how to find |
| --- | --- | --- |
| Python for Beginners - Full Course | freeCodeCamp | https://www.youtube.com/watch?v=eWRfhZUzrAc |
| Python OOP series | Corey Schafer | https://www.youtube.com/playlist?list=PL-osiE80TeTt2d9bfVyTiXJA-UTHn6WwU |
| Python tutorial for beginners | Corey Schafer | Channel: Corey Schafer — search: "Python tutorial for beginners" |

## Exercises

1. **Word-frequency report** — Take a paragraph of English text, lowercase it, strip punctuation, and use `Counter` to print the five most frequent words in an f-string table with aligned counts. Recompute the same table with a plain dict loop and assert the two results are equal.
2. **Extend the Student class** — Add a `letter_grade` method driven by a class-level grade-boundaries dict, tighten the score validator to also reject values above 100, and re-sort the lab's leaderboard to confirm the top student's `__repr__`. Verify the JSON round-trip from the lab still passes its equality assert.
3. **Ledger round-trip** — Write a small expense ledger to an in-memory CSV with `csv.DictWriter` over `io.StringIO`, read it back with `DictReader`, total the amounts per category, and serialize the summary with `json.dumps`. Wrap the parsing in try / except so a row with a non-numeric amount is skipped with a printed warning — the same pure-function/IO split the expense tracker project demands.

Revisit [assessment.md](assessment.md) after attempting each exercise — its answer key shows the reasoning pattern expected.

## Project

The mini project is a dependency-free **Expense tracker CLI**: it reads and writes a CSV ledger, supports add / list / summary commands, handles malformed input gracefully, and keeps pure functions separated from I/O so they can be unit-tested without a terminal. Full specification and rubric: [project/README.md](project/README.md).

## Assessment

Check your understanding with a 10-question knowledge quiz and three practical coding tasks; target 70/100. See [assessment.md](assessment.md).

## Files in this unit

- [README.md](README.md) — this file
- [01-python-foundations.ipynb](01-python-foundations.ipynb) — offline smoke lab (no plots, no downloads, no file I/O)
- [assessment.md](assessment.md) — quiz, practicals, and grading rubric
- [project/README.md](project/README.md) — Expense tracker CLI specification

## Further reading

- Python tutorial (official docs): https://docs.python.org/3/tutorial/
- csv module how-to: https://docs.python.org/3/library/csv.html
- json module: https://docs.python.org/3/library/json.html
- PEP 8 style guide: https://peps.python.org/pep-0008/ and ruff docs: https://docs.astral.sh/ruff/
