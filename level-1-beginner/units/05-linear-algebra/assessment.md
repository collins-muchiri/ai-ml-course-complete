# Unit 05 , Assessment

## Knowledge quiz

1. Multiplying matrices of shape `(n, k)` and `(k, m)` gives a result of shape:
   - A) `(m, n)`
   - B) `(n, m)`
   - C) `(k, k)`
   - D) Multiplication is undefined

2. `u . v = |u| |v| cos(theta)` defines the:
   - A) Cross product
   - B) Dot product
   - C) Norm
   - D) Trace

3. A square matrix is invertible when:
   - A) Its determinant equals zero
   - B) It is symmetric
   - C) Its determinant is nonzero (full rank)
   - D) All entries are positive

4. For any conformable matrix `A`, `A @ I` returns:
   - A) The identity
   - B) `A` itself
   - C) Nothing , undefined
   - D) The transpose of `A`

5. `||x||_2` for `x = (3, -4)` equals:
   - A) 7
   - B) 1
   - C) 25
   - D) 5

6. The eigenvalue equation is:
   - A) `A v = lambda v`
   - B) `A v = v`
   - C) `A = lambda I`
   - D) `v = lambda A`

7. A real symmetric matrix has eigenvalues that are:
   - A) Always complex
   - B) Always zero
   - C) Always negative
   - D) Always real

8. The preferred way to solve `A z = b` numerically is:
   - A) `np.linalg.solve`
   - B) Always compute `inv(A)` then multiply
   - C) Compute the determinant first
   - D) Compute the rank first

9. The rank of `[[1, 2], [2, 4]]` is:
   - A) 2
   - B) 0
   - C) 1
   - D) Undefined

10. In PCA, the first principal component is:
   - A) The mean vector of the data
   - B) The eigenvector of the covariance matrix with the smallest eigenvalue
   - C) Any random unit vector
   - D) The eigenvector of the covariance matrix with the largest eigenvalue

## Practical tasks

**Task 1 , hand-check matmul.** Compute `[[1, 2, 3], [4, 5, 6]] @ [[7, 8], [9, 10], [11, 12]]` by hand and with NumPy. Expected result: `[[58, 64], [139, 154]]`.

**Task 2 , solve a system.** Solve `[[2, 1], [1, 3]] z = [4, 7]` with `np.linalg.solve` and verify `A @ z == b`. Expected solution: `z = (1.0, 2.0)`.

**Task 3 , norms and cosine.** For `u = (1, 0)` and `v = (1, 1)`, compute both L2 norms and the cosine similarity. Expected output: norms 1.0 and 1.4142, cosine `1/sqrt(2) ≈ 0.7071`.

## Answer key

1. B , Inner dimensions (k) cancel, leaving `(n, m)`.
2. B , That identity is the geometric definition of the dot product.
3. C , An inverse exists exactly when the matrix is full rank / det != 0.
4. B , The identity transformation leaves A unchanged.
5. D , The L2 norm is sqrt(9 + 16) = 5.
6. A , Eigenpairs satisfy `A v = lambda v`.
7. D , Symmetric matrices have real eigenvalues and orthogonal eigenvectors.
8. A , `solve` uses stable LU factorization; explicit inverses accumulate error.
9. C , The second row is twice the first, so only one row is independent.
10. D , The top eigenvector of the covariance matrix captures maximum variance.

## Grading rubric

| Criterion | Points |
| --- | --- |
| Knowledge quiz (10 questions x 4) | 40 |
| Practical task 1 | 15 |
| Practical task 2 | 15 |
| Practical task 3 | 15 |
| Code quality (vectorized where possible, clear verifications) | 15 |
| **Total** | **100** |

Pass threshold: **70 / 100**.
