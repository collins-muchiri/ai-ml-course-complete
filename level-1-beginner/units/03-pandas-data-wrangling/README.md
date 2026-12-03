# Unit 03 — pandas Data Wrangling

**Level 1 · Unit 03 · Est. 8 h · Prerequisites: Unit 02**

## Overview

Real machine learning projects spend most of their time on data preparation, and pandas is the standard tool for that job. This unit takes you from raw tables to analysis-ready data: creating and inspecting Series and DataFrames, selecting with loc/iloc and boolean filters, auditing and repairing missing values, split-apply-combine aggregation with groupby, and combining tables with merge and concat. You will also convert dtypes, parse dates, and adopt the method-chaining style that keeps multi-step transforms readable.

## Learning objectives

- Explain the relationship between Series and DataFrame and build both from dicts and CSV
- Inspect data with head, info, describe, and value_counts
- Select data with loc, iloc, boolean masks, and query
- Audit missing data with isnull and repair it with dropna or deliberate fillna strategies (including group-aware medians)
- Aggregate with groupby using split-apply-combine and named aggregations
- Combine tables with merge (inner/left), concat, and understand dtypes and astype
- Parse dates with to_datetime and the .dt accessor, and use map/apply plus method chaining

## Theory

A `Series` is a 1-D labeled array; a `DataFrame` is a table of Series sharing an index. Build from dicts or `read_csv`:

```python
df = pd.DataFrame({"day": ["Sat", "Sun"], "tip": [3.0, 4.5]})
df = pd.read_csv("tips.csv")
```

Inspect with `head`/`tail`, `info()` (dtypes plus memory), `describe()` (numeric summaries), and `value_counts()` (category frequencies). Selection: `df.loc[rows, cols]` is label-based, `df.iloc[i, j]` is positional, boolean masks combine with `&` / `|` (parentheses required), and `df.query("a > 2 and b == 'x'")` is a compact alternative.

Missing data: audit first with `isnull().sum()`, then choose per column — `dropna(how="any")` when gaps are few and random, otherwise fill with a statistic; a group-aware median beats a global one:

```python
df["col"] = df.groupby("key")["col"].transform(lambda s: s.fillna(s.median()))
```

groupby is split-apply-combine: `df.groupby("day")["tip"].agg(n="size", mean="mean")` splits rows by day, applies aggregations, and combines them into a table. Combining tables: `pd.merge(left, right, on="key", how="inner")` joins like SQL; `pd.concat` stacks frames. Dtypes and dates: `astype("category")` compresses repeated strings; `pd.to_datetime` plus the `.dt` accessor give months, weekdays, and more. `map` transforms a Series elementwise and `apply` runs functions over rows or columns — but prefer vectorized operations, and keep multi-step pipelines readable with method chaining:

```python
result = (tips.assign(pct=lambda d: d["tip"] / d["total_bill"])
              .query("total_bill > 10")
              .groupby("day")["pct"].mean())
```

## Lab walkthrough

1. **Load and inspect** — pull tips and penguins via seaborn (small CSV downloads, cached), check shapes, dtypes, head, describe, and value_counts.
2. **Selection** — label-based loc with isin, positional iloc, combined boolean masks, and the query string syntax.
3. **Missing data** — audit penguins nulls, compare dropna vs a species-level median fill via groupby + transform.
4. **Groupby** — mean tip by day, named aggregations by day and smoker, and a day-by-time pivot via unstack.
5. **Combine and transform** — merge a weekend lookup table, concat two slices, astype to category, to_datetime with .dt features, map for elementwise buckets, and a chained pipeline.
6. **Wrap-up** — recap tying each step back to the theory.

## Tools

| Tool | Why it is used here |
| --- | --- |
| pandas | Tables, selection, groupby, merge, missing-data repair |
| seaborn datasets | Small, realistic CSVs (tips, penguins) for practice |
| Jupyter Notebook | Iterative inspection of frames and results |
| numpy (seed) | Course-wide reproducibility convention |

## Video lessons

| Lesson | Channel | Link / how to find |
| --- | --- | --- |
| Pandas series | Corey Schafer | https://www.youtube.com/playlist?list=PL-osiE80TeTsWmV9i9c58mdDCSskI_YdQ |
| Data Analysis with Python - Full Course | freeCodeCamp | https://www.youtube.com/watch?v=r-uOLxNrNk8 |
| Complete Python pandas tutorial | Keith Galli | Channel: Keith Galli — search: "Complete Python pandas tutorial" |

## Exercises

1. **Deeper tips aggregation** — Using the lab's tips data, build a chained pipeline that adds a tip-percentage column with `assign`, filters with `query`, and produces a named aggregation by `smoker` and `time` (count, mean total_bill, mean tip percentage). Pivot the day x time mean tip percentage with `unstack` and state in one sentence which combination tips most generously.
2. **Group-aware repair, quantified** — Audit the penguins nulls, then repair `bill_length_mm` two ways: the global median and the species-level median via `groupby` + `transform`, exactly as in the lab. Report how many rows each strategy touches and how far the two fills diverge per species, and argue which one you would defend in the dataset-dissection project.
3. **Weekend lookup and dtype polish** — Build your own two-column lookup mapping day to a weekend flag, merge it into tips with `how="left"`, convert `day`, `smoker`, and the new flag to category dtype, and compare `info()` memory usage before and after. Finish by querying weekend dinners whose tip percentage exceeds the 75th percentile.

Revisit [assessment.md](assessment.md) after attempting each exercise — its answer key shows the reasoning pattern expected.

## Project

Perform a **dataset dissection** of the penguins data: audit and sensibly repair every missing value, build a per-species summary table, export the cleaned result to CSV, and back five written findings with the numbers you computed. Full specification and rubric: [project/README.md](project/README.md).

## Assessment

Check your understanding with a 10-question knowledge quiz and three practical coding tasks; target 70/100. See [assessment.md](assessment.md).

## Files in this unit

- [README.md](README.md) — this file
- [03-pandas-data-wrangling.ipynb](03-pandas-data-wrangling.ipynb) — lab (first run needs internet for seaborn datasets)
- [assessment.md](assessment.md) — quiz, practicals, and grading rubric
- [project/README.md](project/README.md) — Dataset dissection specification

## Further reading

- pandas documentation: https://pandas.pydata.org/docs/
- 10 minutes to pandas: https://pandas.pydata.org/docs/user_guide/10min.html
- Groupby user guide: https://pandas.pydata.org/docs/user_guide/groupby.html
- Working with missing data: https://pandas.pydata.org/docs/user_guide/missing_data.html
