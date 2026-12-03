# Unit 05 — Linear Algebra for ML

**Level 1 · Unit 05 · Est. 8 h · Prerequisites: Unit 02**

## Overview

Linear algebra is the language every machine learning model is written in: predictions are matrix-vector products, losses are norms, PCA is an eigenvalue problem, and embeddings live in vector spaces. This unit builds real intuition — vectors and dot products with their geometric meaning, matrices as transformations, matmul shape rules, norms and distances, solving linear systems, and the beginnings of eigenvalues, eigenvectors, and SVD. You implement the core operations in pure Python first so the NumPy versions feel earned rather than magic.

## Learning objectives

- Compute dot products and connect them to vector magnitude and the angle between vectors
- Explain matrices as linear transformations and apply the `(n, k) @ (k, m) -> (n, m)` shape rule
- Use identity, transpose, and inverse matrices, and state when an inverse exists (full rank, det != 0)
- Compute L1/L2/Linf norms and Euclidean/Manhattan distances
- Solve `A z = b` with `np.linalg.solve` and detect singular matrices with rank
- Verify eigenpairs `A v = lambda v` with `np.linalg.eigh` on symmetric matrices
- Project 2-D data onto a principal axis and interpret the captured variance (PCA preview)

## Theory

Vectors: the dot product `u . v = sum(u_i * v_i) = |u| |v| cos(theta)` is simultaneously an aggregation and a similarity measure — aligned vectors score high, orthogonal vectors score zero.

Matrices are linear transformations of vectors, and multiplication composes transformations. Shapes must chain:

```text
(n, k) @ (k, m) -> (n, m)
entry C[i][j] = dot(row A_i, column B_j)
A @ I = A          A @ A^-1 = I   (inverse exists only when det != 0 / full rank)
```

Norms measure magnitude: `||x||_1 = sum |x_i|`, `||x||_2 = sqrt(sum x_i^2)`, `||x||_inf = max |x_i|`; distances are norms of differences. Solving `A z = b` should use `np.linalg.solve` (LU-based, stable) rather than an explicit inverse. A matrix is singular when its rows are dependent (rank < n) — it collapses some nonzero vector to zero and has no inverse. Eigenpairs `A v = lambda v` describe directions a transformation only scales; symmetric matrices have real eigenvalues and orthogonal eigenvectors, which is why covariance matrices are so well-behaved. SVD generalizes this to every matrix via `U Sigma V^T`. ML runs on all of it: a linear model's prediction is `X @ w`, distances power k-NN and clustering, and PCA projects data onto the top eigenvectors of the covariance matrix.

## Lab walkthrough

1. **Vectors and dot products** — implement the dot product in pure Python, verify against `np.dot`, compute the cosine of the angle between vectors, and race the two implementations on 1000-dimensional vectors.
2. **Matrix multiplication** — implement matmul in pure Python (ikj loop order), check a 2x2 case by hand, then race it against NumPy on 150x150 matrices to feel the shape rule and the speed gap.
3. **Identity, inverse, norms** — verify `A @ I = A` and `A @ inv(A) = I`, compute L1/L2/Linf norms and Euclidean/Manhattan distances.
4. **Solving systems** — solve `A z = b`, verify, then inspect rank and watch a singular matrix map a nonzero vector to zero.
5. **Eigen and SVD** — eigendecompose a symmetric 2x2 matrix with `eigh`, verify `A v = lambda v` on both components, reconstruct a 4x4 symmetric case, and check SVD factor shapes.
6. **PCA preview** — draw 500 points from an anisotropic Gaussian, eigendecompose the covariance matrix, project onto the principal axis, and print the share of variance captured.
7. **Wrap-up** — connect each operation to the ML algorithm that uses it.

## Tools

| Tool | Why it is used here |
| --- | --- |
| numpy (np.linalg) | Dot, matmul, solve, norm, matrix_rank, eigh, svd |
| Pure Python lists | Building the operations from scratch to expose the mechanics |
| `time.perf_counter` | Timing the pure-Python vs NumPy implementations |
| `np.random.default_rng(42)` | Reproducible random vectors and matrices |

## Video lessons

| Lesson | Channel | Link / how to find |
| --- | --- | --- |
| Essence of Linear Algebra | 3Blue1Brown | https://www.youtube.com/playlist?list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab |
| numpy.linalg reference (official docs) | NumPy | https://numpy.org/doc/stable/reference/routines.linalg.html |

## Exercises

1. **Angle geometry at scale** — Draw 500 random vector pairs from `np.random.default_rng(42)`, compute each pair's angle from `u . v = |u| |v| cos(theta)` using your pure-Python dot product, and verify the angles match the `np.dot`-based values. Scale one vector by 10 and show the angle is unchanged, then construct an orthogonal pair whose dot product is 0.
2. **Solve, then break it** — Build a random 5x5 system `A z = b` and solve it both with `np.linalg.solve` and with an explicit inverse, comparing residuals `A @ z - b` and timings. Then duplicate one row of `A` to make it singular, confirm with `np.linalg.matrix_rank`, and explain exactly what breaks and why.
3. **Two-component projection** — Extend the lab's PCA preview: after eigendecomposing the covariance of the 500 anisotropic Gaussian points, project onto the top two eigenvectors, report each component's share of variance, and verify the two eigenvectors are orthogonal (dot product ≈ 0). Explain why symmetric matrices guarantee orthogonal eigenvectors and what that means for PCA.

Revisit [assessment.md](assessment.md) after attempting each exercise — its answer key shows the reasoning pattern expected.

## Project

Build a **matrix toolkit from scratch**: implement matrix multiplication, transpose, and a Gauss-Jordan inverse in pure Python, then validate all three against `numpy.linalg` on random matrices and report the maximum absolute errors. Full specification and rubric: [project/README.md](project/README.md).

## Assessment

Check your understanding with a 10-question knowledge quiz and three practical coding tasks; target 70/100. See [assessment.md](assessment.md).

## Files in this unit

- [README.md](README.md) — this file
- [05-linear-algebra.ipynb](05-linear-algebra.ipynb) — offline smoke lab (no plots, no downloads, no file I/O)
- [assessment.md](assessment.md) — quiz, practicals, and grading rubric
- [project/README.md](project/README.md) — Matrix toolkit specification

## Further reading

- NumPy linear algebra module reference: https://numpy.org/doc/stable/reference/routines.linalg.html
- NumPy documentation: https://numpy.org/doc/
- Broadcasting basics (needed for vectorized geometry): https://numpy.org/doc/stable/user/basics.broadcasting.html
- scikit-learn decomposition (PCA, where this leads): https://scikit-learn.org/stable/user_guide.html
