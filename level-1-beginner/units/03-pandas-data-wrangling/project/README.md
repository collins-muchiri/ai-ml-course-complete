# Unit 03 Project — Dataset Dissection

## Goal

Take one real dataset — the seaborn penguins — from raw to analysis-ready: audit every missing value, repair it with a justified strategy, produce a per-species summary table, export the cleaned result, and write five findings that a reader could verify from your numbers. This mirrors the cleaning half of every ML project.

## Dataset

`penguins` from seaborn: 344 rows, 7 columns (species, island, bill length/depth, flipper length, body mass, sex). First load downloads a small CSV from the seaborn dataset repository and caches it; afterwards it works offline.

## Requirements

- [ ] Load the dataset with `sns.load_dataset("penguins")` and document shape and dtypes before any cleaning
- [ ] Audit missing values per column and report the table
- [ ] Justify a repair strategy per column: drop rows where the whole measurement block is missing, fill numeric gaps with a species-level median (`groupby` + `transform`), fill categorical gaps with the mode or an explicit `"Unknown"` label
- [ ] Build a per-species summary table: count, mean and median bill length, mean and median body mass, mean flipper length
- [ ] Export the cleaned, non-null table to `penguins_clean.csv` without the index column
- [ ] Assert the exported file reloads with zero nulls
- [ ] Write exactly 5 findings, each one sentence, each backed by a number from your tables (for example: which species is heaviest on average, and by how much)

## Deliverables

- `dissection.ipynb` (or a script) implementing the pipeline above
- `penguins_clean.csv` — the exported cleaned table
- The five findings written in markdown at the end of the notebook or report

## Rubric

| Criterion | Points |
| --- | --- |
| Cleaning correctness and per-column justification | 25 |
| Per-species summary table (right groups, right statistics) | 25 |
| Export validity (no index column, reloads with zero nulls) | 15 |
| Findings: exactly five, specific, number-backed | 20 |
| Code quality (chaining style, no warnings, clear labels) | 15 |
| **Total** | **100** |

Pass threshold: **70 / 100**.
