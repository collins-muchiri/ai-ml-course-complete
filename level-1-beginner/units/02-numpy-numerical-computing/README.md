# Unit 02 — NumPy Numerical Computing

**Level 1 · Unit 02 · Est. 6 h · Prerequisites: Unit 01**

## Overview

NumPy is the numeric substrate of the entire Python ML stack — pandas, scikit-learn, matplotlib, and PyTorch all pass arrays around underneath. This unit teaches the ndarray model (shape, dtype, strides), array creation and reshaping, indexing with slices, masks, and fancy indexing, the three broadcasting rules, vectorized ufuncs, and axis-wise reductions. You finish by proving to yourself why vectorization matters, timing a Python loop against NumPy on one million floats, and previewing the matrix operations that linear models are made of.

## Learning objectives

- Describe ndarray anatomy: shape, ndim, dtype, itemsize, and the intuition behind strides
- Create arrays with array, zeros, ones, arange, linspace, and a seeded `np.random.default_rng(42)` generator
- Reshape, flatten, and stack arrays; explain when operations return views vs copies
- Index arrays with basic slices, boolean masks, and fancy indexing
- Predict output shapes using the three broadcasting rules
- Replace loops with ufuncs and reduce along axes with sum, mean, and argmax
- Use `np.where` for vectorized branching and `np.dot` / `@` for matrix-vector products

## Theory

An `ndarray` is one contiguous block of memory described by a `dtype`, a `shape`, and `strides` (how many bytes to jump per dimension). That is why vectorized operations are fast: they run in compiled C over this block instead of looping element-by-element in Python.

```python
a = np.arange(12).reshape(3, 4)
a.shape      # (3, 4)
a.dtype      # int64
a.strides    # (32, 8)  bytes
```

Creation: `np.array`, `np.zeros`, `np.ones`, `np.arange`, `np.linspace`, and the modern random API `rng = np.random.default_rng(42)` with `rng.random`, `rng.integers`, `rng.normal`. Reshaping and stacking: `reshape` returns a view when possible, `vstack`/`hstack` glue arrays. Basic slices are **views** — mutating them mutates the parent — while boolean masks and fancy indexing return **copies**.

Broadcasting — three rules:

```text
1. Pad the smaller shape with 1s on the LEFT until ndim matches.
2. Dimensions must be equal or 1 to be compatible.
3. Size-1 dimensions are virtually stretched to match (no memory copied).

(4, 3) + (3,)   -> (4, 3)      (3, 1) + (1, 3) -> (3, 3)
```

Ufuncs (`np.exp`, `np.sqrt`, `+`, `*`) apply elementwise in C. Reductions take an `axis` that names the dimension that **disappears**: for `M` of shape `(4, 6)`, `M.mean(axis=0)` has shape `(6,)` (one value per column) and `axis=1` gives `(4,)` (one per row). `argmax` returns the index of the first maximum, and `np.where(cond, a, b)` is a vectorized if/else. The linear-algebra preview matters for ML: `A @ w` is the matrix-vector product behind `y_hat = X @ w` in regression. To persist arrays in your own projects, use `np.savez("file.npz", x=x)` and `np.load("file.npz")`.

## Lab walkthrough

1. **Setup and anatomy** — inspect shape, dtype, itemsize, and strides; create arrays with array/zeros/ones/arange/linspace/default_rng.
2. **Reshape, stack, index** — flatten, rebuild via vstack/hstack; prove slices are views and fancy indexing copies; use boolean masks and paired fancy indexing.
3. **Broadcasting drills** — demonstrate the three rules, then solve four classics: normalize columns, pairwise distances via `(4,1,3) - (1,4,3)`, one-hot encoding of labels, and a rolling mean.
4. **Reductions** — sums, means, and argmax along axes; `np.where` for vectorized branching.
5. **Image-like array** — flip, crop, and clip an 8x8 array as if it were a grayscale image.
6. **Timing showdown** — sum of squares over 1,000,000 floats: Python loop vs `np.dot`; observe the order-of-magnitude speedup.
7. **Wrap-up** — the final cell recaps what each drill taught.

## Tools

| Tool | Why it is used here |
| --- | --- |
| NumPy | Arrays, broadcasting, vectorized math, `np.linalg` preview |
| Jupyter Notebook | Cell-by-cell execution and shape inspection |
| `time.perf_counter` | Micro-benchmarking the loop vs vectorized timing |
| `np.random.default_rng(42)` | Reproducible random data for every exercise |

## Video lessons

| Lesson | Channel | Link / how to find |
| --- | --- | --- |
| Data Analysis with Python - Full Course | freeCodeCamp | https://www.youtube.com/watch?v=r-uOLxNrNk8 |
| NumPy full course | freeCodeCamp | Channel: freeCodeCamp — search: "NumPy full course" |
| NumPy quickstart (official docs) | NumPy | https://numpy.org/doc/stable/user/quickstart.html |

## Exercises

1. **Row-wise standardization** — Draw a (6, 4) matrix from `np.random.default_rng(42)` and, without loops, compute per-row z-scores and per-column min-max scaling to [0, 1]. Predict each output's shape from the three broadcasting rules before running, then verify the means and standard deviations along the intended axis.
2. **Views vs copies detective** — Build a (5, 5) array, take a corner slice and a boolean-mask subset, and mutate both. Use `np.shares_memory` and the `.base` attribute to prove the slice is a view while the masked subset is a copy, then repeat the check after `reshape` and after `ravel` on a non-contiguous array.
3. **Pairwise nearest neighbors** — Generate 200 random 3-D points, compute the full 200x200 Euclidean distance matrix with the `(200, 1, 3) - (1, 200, 3)` broadcasting trick from the lab, mask the zero self-distances, and use `argmin` along axis 1 to report each point's nearest neighbor. Spot-check three rows against `np.linalg.norm` computed pair by pair.

Revisit [assessment.md](assessment.md) after attempting each exercise — its answer key shows the reasoning pattern expected.

## Project

Build a **vectorized statistics library**: implement mean, variance, standard deviation, percentiles, and a correlation matrix from scratch using only raw array arithmetic (no `np.mean`, `np.std`, `np.percentile`, or `np.corrcoef`), then validate every function against NumPy on seeded random data. Full specification and rubric: [project/README.md](project/README.md).

## Assessment

Check your understanding with a 10-question knowledge quiz and three practical coding tasks; target 70/100. See [assessment.md](assessment.md).

## Files in this unit

- [README.md](README.md) — this file
- [02-numpy-numerical-computing.ipynb](02-numpy-numerical-computing.ipynb) — offline smoke lab (no plots, no downloads, no file I/O)
- [assessment.md](assessment.md) — quiz, practicals, and grading rubric
- [project/README.md](project/README.md) — Vectorized statistics library specification

## Further reading

- NumPy documentation: https://numpy.org/doc/
- NumPy absolute basics tutorial: https://numpy.org/doc/stable/user/absolute_beginners.html
- Broadcasting rules in depth: https://numpy.org/doc/stable/user/basics.broadcasting.html
- NumPy random Generator reference: https://numpy.org/doc/stable/reference/random/generator.html
