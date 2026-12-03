# Unit 02 , Assessment

## Knowledge quiz

1. `a = np.arange(6).reshape(2, 3)` , what is `a.shape`?
   - A) `(2, 3)`
   - B) `(3, 2)`
   - C) `(6,)`
   - D) `(1, 6)`

2. Broadcasting `shape (4, 3) + shape (3,)` produces:
   - A) An error
   - B) shape `(3, 4)`
   - C) shape `(4, 3)`
   - D) shape `(4, 1)`

3. For `M` of shape `(4, 6)`, `M.mean(axis=0)` returns an array of shape:
   - A) `(4,)`
   - B) A scalar
   - C) `(6,)`
   - D) `(1, 6)`

4. Which indexing operation always returns a copy?
   - A) A basic slice like `M[:, 1:3]`
   - B) `M.reshape(-1)`
   - C) `M.T`
   - D) Boolean-mask / fancy indexing like `M[M > 5]`

5. Broadcasting rule 1 says: pad the smaller array's shape with 1s on the:
   - A) Left
   - B) Right
   - C) Both ends
   - D) It drops extra dimensions instead

6. `np.where(x > 0, x, 0.0)` returns:
   - A) The indices of the positive values
   - B) `x` with negative values replaced by 0.0
   - C) A boolean mask
   - D) The count of positive values

7. `rng = np.random.default_rng(42)` gives you:
   - A) The legacy global RNG
   - B) A distribution object
   - C) A reproducible `Generator` instance
   - D) An integer array

8. `np.array([1, 2, 3]) / np.array([2, 2, 2])` produces an array of dtype:
   - A) int64
   - B) float64
   - C) bool
   - D) It raises a TypeError

9. `a.argmax(axis=1)` returns:
   - A) The maximum value of each row
   - B) The flattened maximum
   - C) Sorted indices
   - D) The index of the first maximum in each row

10. Strides describe:
    - A) The dtype size only
    - B) How many bytes to step in memory per dimension
    - C) The array shape
    - D) A C vs Fortran order flag

## Practical tasks

**Task 1 , normalize columns.** Column-normalize `M = np.array([[1.0, 2.0], [3.0, 4.0], [5.0, 6.0]])`. Expected output: both column means are 0 and both column stds are 1; column 0 becomes `[-1.41421356, 0.0, 1.41421356]` and column 1 matches it.

**Task 2 , one-hot encoding.** Convert labels `np.array([2, 0, 1, 1])` over 4 classes into a one-hot matrix. Expected output:

```
[[0 0 1 0]
 [1 0 0 0]
 [0 1 0 0]
 [0 1 0 0]]
```

**Task 3 , pairwise distances.** For the points `(0, 0)`, `(3, 4)`, `(6, 8)` compute the 3x3 pairwise Euclidean distance matrix with broadcasting (no loops). Expected output: a symmetric matrix with zero diagonal where `D[0,1] = 5`, `D[1,2] = 5`, `D[0,2] = 10`.

## Answer key

1. A , `reshape(2, 3)` lays out the 6 values as 2 rows and 3 columns.
2. C , The `(3,)` shape is padded to `(1, 3)` and stretched over the 4 rows.
3. C , `axis=0` collapses rows, leaving one mean per column.
4. D , Boolean masks and fancy indexing build a new array; slices and reshape are views.
5. A , Leading 1s are prepended so ndim matches before comparing dimensions.
6. B , `np.where` selects elementwise between `x` and `0.0` based on the condition.
7. C , `default_rng(42)` returns a modern Generator with a reproducible stream.
8. B , True division always promotes integers to float64.
9. D , `argmax` returns indices of the first occurrence of the maximum along the axis.
10. B , Strides are the byte jumps needed to move along each dimension.

## Grading rubric

| Criterion | Points |
| --- | --- |
| Knowledge quiz (10 questions x 4) | 40 |
| Practical task 1 | 15 |
| Practical task 2 | 15 |
| Practical task 3 | 15 |
| Code quality (vectorized, no unnecessary loops, clear prints) | 15 |
| **Total** | **100** |

Pass threshold: **70 / 100**.
