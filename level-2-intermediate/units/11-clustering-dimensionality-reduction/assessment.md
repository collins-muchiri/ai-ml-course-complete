# Unit 11 — Assessment

## Knowledge quiz

Each question is worth 4 points (10 x 4 = 40).

**Q1. k-means minimizes which objective?**
- A. Silhouette score
- B. Inertia: total squared distance from points to their assigned centroids
- C. Adjusted Rand index
- D. Between-cluster variance only

**Q2. Why can inertia alone never be used to pick k?**
- A. It is too slow to compute
- B. It decreases monotonically as k grows, reaching 0 at k = n
- C. It is negative for large k
- D. It requires labels

**Q3. In the silhouette formula s(i) = (b - a)/max(a, b), the quantity a(i) is:**
- A. Mean distance from i to points in the nearest other cluster
- B. Mean distance from i to points in its own cluster
- C. Distance from i to its centroid
- D. The cluster's inertia

**Q4. Two clusters found by k-means on two-moons data look wrong because k-means:**
- A. Cannot handle numeric features
- B. Assumes roughly spherical, convex clusters around centroids
- C. Requires PCA first
- D. Cannot run with k = 2

**Q5. In DBSCAN, a point is labeled noise when:**
- A. It is far from every centroid
- B. It is neither a core point nor within eps of a core point
- C. Its silhouette is negative
- D. It belongs to a cluster smaller than min_samples

**Q6. Raising DBSCAN's eps (too far) typically causes:**
- A. Many tiny clusters
- B. All points merged into one cluster
- C. More noise points
- D. A crash

**Q7. PCA's explained variance ratio for component i is:**
- A. lambda_i / sum of all eigenvalues of the covariance matrix
- B. The i-th singular value squared, unnormalized
- C. The correlation between component i and the target
- D. The share of rows component i explains

**Q8. Reconstructing digits from their top-k PCA components minimizes:**
- A. Classification error
- B. Squared reconstruction error among all linear k-dimensional projections
- C. Cluster entropy
- D. The number of components

**Q9. t-SNE and UMAP are best treated as:**
- A. Feature extractors to feed classifiers
- B. Visualization tools for exploring local structure
- C. Replacements for PCA in pipelines
- D. Clustering algorithms themselves

**Q10. Before k-means or PCA you should standardize because:**
- A. Both algorithms sort features alphabetically
- B. Both are scale sensitive — distances/variance get dominated by large-range features
- C. Standardization removes outliers
- D. sklearn requires float32 input

## Practical tasks

**P1. k sweep on standardized wine (15 points).** Standardize the wine data (fit on
all rows — this is unsupervised; document that choice). For k in 2..8, fit
`KMeans(n_init=10, random_state=42)` and print inertia and silhouette. State your
chosen k from the elbow and from the best silhouette, and note whether they agree.

**P2. DBSCAN sensitivity (15 points).** On `make_moons(n_samples=600, noise=0.1,
random_state=42)` (standardized), sweep eps over at least 6 values with
`min_samples=5`. Print cluster count, noise points, and ARI vs the true moon labels
for each eps. Report the eps that best recovers the moons and describe what happens
at both extremes.

**P3. PCA report (15 points).** Fit PCA on the digits data and report: (a) explained
variance ratios of the first 10 components, (b) components needed for 90% and 95%
variance, (c) reconstruction MSE using 95% components via `inverse_transform`,
compared with the total pixel variance. Write one sentence interpreting the
compression ratio.

## Answer key

Quiz: 1-B, 2-B, 3-B, 4-B, 5-B, 6-B, 7-A, 8-B, 9-B, 10-B.
- 1-B: k-means is coordinate descent on within-cluster squared distance.
- 2-B: inertia is monotonically non-increasing in k, so more clusters always look better.
- 3-B: a(i) is intra-cluster cohesion; b(i) is separation to the nearest foreign cluster.
- 4-B: k-means partitions space into Voronoi cells — convex, round-ish clusters.
- 5-B: DBSCAN's noise class is for points not density-reachable from any core.
- 6-B: too-large eps chains every point into one giant cluster.
- 7-A: eigenvalue share of total variance, by definition.
- 8-B: PCA projection is the optimal linear compression in squared error.
- 9-B: their 2D distances are not faithful globally; use them to look, not to model.
- 10-B: both methods are Euclidean-distance/variance based, hence scale sensitive.

Practical answers: P1 the elbow and the silhouette maximum both usually indicate
k = 3 on standardized wine (silhouette ~0.28 at k = 3). P2 with noise=0.1, an eps
around 0.3 recovers two clusters with near-perfect ARI; too-small eps fragments the
moons (many clusters + heavy noise), too-large eps merges them into one. P3 digits
need ~21 components for 90% and ~29 for 95%; reconstruction MSE is roughly 1-2 units
versus pixel variance ~52 — about 30x compression with low distortion.

## Grading rubric

| Component | Points | What earns full marks |
|---|---|---|
| Knowledge quiz | 40 | 8+ correct with verified reasoning |
| Practical 1 — k sweep | 15 | full table, k justified by two criteria |
| Practical 2 — DBSCAN sensitivity | 15 | >= 6 eps values, ARI reported, extremes explained |
| Practical 3 — PCA report | 15 | all three quantities plus interpretation |
| Code quality | 15 | seed 42, comments, scaling applied, runs top-to-bottom |
| **Total** | **100** | **pass >= 70** |
