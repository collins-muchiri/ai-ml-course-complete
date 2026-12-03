# Unit 01 — Assessment

## Knowledge quiz

1. After `x = [1, 2, 3]; y = x; y.append(4)`, what is `len(x)`?
   - A) 3
   - B) 4
   - C) A TypeError is raised
   - D) It depends on the Python version

2. Which function signature is a bug waiting to happen?
   - A) `def add(a, b=0)`
   - B) `def add(a, b=None)`
   - C) `def add(a, items=[])`
   - D) `def add(*args)`

3. What does `f"{3.14159:.2f}"` evaluate to?
   - A) `"3.1"`
   - B) `"3.142"`
   - C) `"3.14"`
   - D) `"03.14"`

4. Inside a function, a name that is never assigned in the function body and is not found in any enclosing scope is looked up next in:
   - A) The local scope again
   - B) The builtins
   - C) The class scope
   - D) The global (module) scope

5. What is `[n * n for n in range(4) if n % 2 == 0]`?
   - A) `[0, 4]`
   - B) `[0, 1, 4, 9]`
   - C) `[0, 2, 4]`
   - D) `[4]`

6. In `try / except / else / finally`, the `else` block runs when:
   - A) An exception was raised in the `try` block
   - B) `return` is used inside `try`
   - C) Always, right before `finally`
   - D) No exception was raised in the `try` block

7. `csv.DictReader` on a file with header `date,item,amount` yields rows as:
   - A) Lists of strings
   - B) Dicts keyed by the header names
   - C) Tuples of values
   - D) NamedTuples

8. `json.dumps({"a": [1, 2]})` returns:
   - A) A JSON string
   - B) A dict
   - C) A bytes object
   - D) A file object

9. Which statement about class attributes is true?
   - A) They are re-created for every instance
   - B) They cannot be read from instances
   - C) They are shared by all instances unless an instance assigns its own with the same name
   - D) They must be declared private

10. The main reason to use a virtual environment for a project is to:
    - A) Make Python run faster
    - B) Isolate the project's dependencies from other projects and the system Python
    - C) Encrypt source files
    - D) Avoid writing imports

## Practical tasks

**Task 1 — string stats function.** Write `word_stats(text)` that returns a tuple `(word_count, unique_count, average_word_length)` with the average rounded to 2 decimals. Expected output for `"Data beats opinion every single time"`:

```
(6, 6, 5.17)
```

**Task 2 — extend the Student class.** Add a `best_subject()` method returning `(subject, score)` for the highest score (first on ties). Expected output for `Student("Ada").add_score("math", 91).add_score("stats", 84).best_subject()`:

```
('math', 91)
```

**Task 3 — robust CSV totals.** Given the rows `[["2024-01-03","coffee","4.50"], ["2024-01-05","coffee","4.50"], ["2024-01-07","keyboard","45.99"], ["2024-01-09","mouse","abc"]]`, write a function that totals valid amounts per item, skips malformed rows, and reports how many rows were skipped. Expected output:

```
{'coffee': 9.0, 'keyboard': 45.99}
skipped 1 malformed row(s)
```

## Answer key

1. B — `y = x` makes both names reference the same list object, so the append is visible through `x`.
2. C — A mutable default (`[]`) is created once at definition time and shared across all calls.
3. C — `:.2f` formats the float with exactly two decimal places.
4. D — LEGB lookup order is Local, Enclosing, Global, Builtins; after Local and Enclosing comes Global.
5. A — `range(4)` yields 0-3, the filter keeps 0 and 2, and their squares are 0 and 4.
6. D — `else` runs only when the `try` block completed without raising.
7. B — `DictReader` maps each row's values to the header names as keys.
8. A — `dumps` serializes a Python object into a JSON-formatted string.
9. C — Class attributes live on the class and are shared until an instance shadows them.
10. B — Virtual environments isolate per-project packages and versions.

## Grading rubric

| Criterion | Points |
| --- | --- |
| Knowledge quiz (10 questions x 4) | 40 |
| Practical task 1 | 15 |
| Practical task 2 | 15 |
| Practical task 3 | 15 |
| Code quality (PEP 8, clear names, no mutable defaults, errors handled) | 15 |
| **Total** | **100** |

Pass threshold: **70 / 100**.
