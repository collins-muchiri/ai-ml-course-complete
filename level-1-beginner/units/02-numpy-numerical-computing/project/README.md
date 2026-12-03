# Unit 02 Project - Vectorized Statistics Library

## Goal

Rebuild the core descriptive statistics on top of raw NumPy array arithmetic, proving you can think in broadcasting and reductions instead of loops. Every function must be validated against NumPy itself on seeded random data - you are allowed to use NumPy for the reference values and for arithmetic primitives, but not for the statistical functions being reimplemented.

## Dataset

Data you generate yourself with a seeded generator - no downloads. Create `rng = np.random.default_rng(42)`, then use a `(1000, 5)` float matrix and a 100,000-element vector as your test fixtures so validation runs on realistic shapes.

## Requirements

- [ ] Implement `mean(a)`, `variance(a, ddof=0)`, `std(a, ddof=0)` using only array arithmetic and reductions you build yourself (sum, subtraction, division are fine)
- [ ] No forbidden calls anywhere in your implementation: `np.mean`, `np.var`, `np.std`, `np.percentile`, `np.quantile`, `np.median`, `np.corrcoef`, `np.cov`
- [ ] Implement `percentile(a, q)` supporting the default linear interpolation, matching `np.percentile` on random inputs
- [ ] Implement `correlation_matrix(X)` by standardizing columns and combining them with array operations (diagonal must be exactly 1)
- [ ] Support both 1-D vectors and (columns of) 2-D matrices for mean/variance/std
- [ ] Validate every function with `np.allclose` against the NumPy equivalent on the seeded fixtures, and print a pass/fail table
- [ ] Include consistency checks: `std == sqrt(variance)` and `correlation_matrix` diagonal is all ones
- [ ] Print a one-line timing comparison of a naive Python-loop `mean` vs your vectorized `mean` on the 100k vector

## Deliverables

- `stats_lib.py` - the five functions, documented
- `validate.py` (or a notebook) - the seeded validation harness printing the pass/fail table and timing comparison
- A short README note listing your measured validation results

## Rubric

| Criterion | Points |
| --- | --- |
| Correctness vs NumPy on all five functions (seeded random data) | 40 |
| No forbidden statistical calls used | 15 |
| Edge cases handled: ddof, interpolation, matrix columns, diagonal-ones check | 15 |
| Validation harness is clear and reproducible (seeded, pass/fail table) | 15 |
| Code quality (PEP 8, docstrings, vectorized, no dead code) | 15 |
| **Total** | **100** |

Pass threshold: **70 / 100**.
