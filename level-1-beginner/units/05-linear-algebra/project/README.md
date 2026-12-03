# Unit 05 Project - Matrix Toolkit from Scratch

## Goal

Implement the three workhorse matrix operations - multiplication, transpose, and inversion - in pure Python with no NumPy in the implementations, then validate them against `numpy.linalg` on random matrices. The goal is to demystify the operations every ML model depends on, and to give you a reusable accuracy harness.

## Dataset

Random matrices you generate with a seeded NumPy generator (`np.random.default_rng(42)`): shapes like 2x2, 3x3, 10x10, and 50x50 - well-conditioned, checked with `np.linalg.det` before inverting. No downloads.

## Requirements

- [ ] Implement `matmul(A, B)` in pure Python with correct shape handling and a clear error for mismatched inner dimensions
- [ ] Implement `transpose(A)` in pure Python
- [ ] Implement `inverse(A)` using Gauss-Jordan elimination with partial pivoting, raising a clear error when a pivot is (near) zero - i.e., the matrix is singular
- [ ] No NumPy inside the three implementations (NumPy is allowed only in the validation harness)
- [ ] Validate `matmul` and `transpose` against NumPy on random matrices of sizes 2, 3, 10, and 50, reporting max absolute error per size
- [ ] Validate `inverse` by checking `A @ inv(A) ≈ I` (max abs error) and by comparing against `np.linalg.inv` on at least three random well-conditioned matrices
- [ ] Include a singular-matrix test (e.g., rows that are multiples) and show your code raises instead of returning garbage
- [ ] Print a results table: operation, shape, max abs error, pass/fail

## Deliverables

- `matrix_toolkit.py` - the three operations, documented
- `validate.py` (or a notebook) - the seeded validation harness printing the results table
- A short README note reporting your measured max absolute errors

## Rubric

| Criterion | Points |
| --- | --- |
| matmul correctness incl. shape errors | 25 |
| transpose correctness | 10 |
| Gauss-Jordan inverse with pivoting and singularity error | 30 |
| Validation harness (seeded, error table, all checks present) | 20 |
| Code quality (PEP 8, docstrings, no NumPy in implementations) | 15 |
| **Total** | **100** |

Pass threshold: **70 / 100**.
