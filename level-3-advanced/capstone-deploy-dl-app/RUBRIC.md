# Capstone III — Grading Rubric

Score yourself honestly before declaring done. **Pass: 70 / 100.**

| # | Criterion | What excellent looks like | Points |
|---|---|---|---|
| 1 | Working public demo | Space builds and serves; inference < 2 s on CPU; handles empty/garbage input gracefully | 25 |
| 2 | Model choice & metrics | Model justified; metrics reported against a baseline (e.g., TF-IDF); honest test-set numbers | 15 |
| 3 | Model card quality | Intended use, data, metrics, limitations, bias, reproduction steps — all present and true | 15 |
| 4 | App UX | Clear title/description, examples, readable output formatting | 15 |
| 5 | Tests | pytest suite passes; includes data-contract or behavior test; runs in CI | 15 |
| 6 | Repo hygiene & CI | Green badge, lint clean, no secrets, no large files in Git, clear README | 15 |

## Bonus

- +5: latency measured and documented in the model card
- +5: graceful offline fallback path in the app code

## Common failure modes

- Space builds locally but fails on Spaces (missing `requirements.txt` pin, hardcoded paths)
- Model card repeats marketing claims with no metrics behind them
- Tests import the model at module level so CI downloads gigabytes — mock or guard it
