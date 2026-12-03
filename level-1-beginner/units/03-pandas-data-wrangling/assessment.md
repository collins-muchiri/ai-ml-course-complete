# Unit 03 - Assessment

## Knowledge quiz

1. `df.iloc[0:3]` selects:
   - A) The first three rows by position
   - B) The rows labeled 0 through 3 inclusive
   - C) Rows via a boolean mask
   - D) The first three columns

2. `df.loc[df["a"] > 2]` is:
   - A) Positional indexing
   - B) Label-based boolean filtering
   - C) A SQL statement
   - D) A concatenation

3. The default value of `how` in `dropna()` is:
   - A) `"any"`
   - B) `"all"`
   - C) `"none"`
   - D) `"first"`

4. `groupby` implements the pattern:
   - A) Sort, filter, export
   - B) Join, union, dedupe
   - C) Split, apply, combine
   - D) Reshape, pivot, melt

5. `merge(how="inner")` keeps:
   - A) All rows from the left table
   - B) All rows from the right table
   - C) Only rows whose key appears in both tables
   - D) The Cartesian product of both tables

6. `df["col"].astype("category")` changes the:
   - A) Values themselves
   - B) Dtype of the column
   - C) Index
   - D) Shape of the DataFrame

7. `pd.to_datetime` does:
   - A) Formats dates back to strings
   - B) Parses strings into a datetime64 Series
   - C) Converts only to Unix epochs
   - D) Resamples a time series

8. On a Series, `.map` applies a function:
   - A) Elementwise to each value
   - B) Per group
   - C) Only to the index
   - D) Only to numeric columns

9. Filling missing values with `groupby(...)["col"].transform(lambda s: s.fillna(s.median()))` performs:
   - A) String parsing
   - B) Group-aware imputation
   - C) Dtype casting
   - D) A date offset

10. The main benefit of method chaining style is:
    - A) Readability and fewer temporary variables
    - B) A guaranteed speedup
    - C) Automatic parallelism
    - D) It is required syntax in pandas

## Practical tasks

**Task 1 - missing-value audit.** Load the penguins dataset and produce a per-column missing-value table sorted descending. Expected output: a table where `sex` has the most missing values and the four numeric measurement columns each have the same small number of gaps; state how many rows `dropna()` would remove.

**Task 2 - tiny groupby.** Given `df = pd.DataFrame({"k": ["a", "a", "b", "b", "b"], "v": [1, 3, 2, 4, 6]})`, compute the mean of `v` per `k`. Expected output:

```
k
a    2.0
b    4.0
Name: v, dtype: float64
```

**Task 3 - merge and fill.** Given `orders = pd.DataFrame({"item": ["pen", "ink", "pen"], "qty": [2, 1, 5]})` and `prices = pd.DataFrame({"item": ["pen", "ink"], "price": [1.5, 3.0]})`, merge them and add a `total` column. Expected output: three rows where totals are `[3.0, 3.0, 7.5]`.

## Answer key

1. A - `iloc` slices by integer position, exclusive of the stop index.
2. B - `loc` accepts a boolean mask built from label-based column access.
3. A - By default a row is dropped if any of its values is null.
4. C - groupby splits rows into groups, applies an aggregation, combines results.
5. C - Inner joins keep only keys present in both tables.
6. B - `astype` changes the dtype (values are unchanged, storage becomes category codes).
7. B - It parses date-like strings into datetime64 values.
8. A - `Series.map` is elementwise; `apply` is the more general alternative.
9. B - The median is computed per group, so imputation respects group structure.
10. A - Chaining removes intermediates and reads top-to-bottom like a recipe.

## Grading rubric

| Criterion | Points |
| --- | --- |
| Knowledge quiz (10 questions x 4) | 40 |
| Practical task 1 | 15 |
| Practical task 2 | 15 |
| Practical task 3 | 15 |
| Code quality (chaining, no chained-assignment warnings, clear prints) | 15 |
| **Total** | **100** |

Pass threshold: **70 / 100**.
