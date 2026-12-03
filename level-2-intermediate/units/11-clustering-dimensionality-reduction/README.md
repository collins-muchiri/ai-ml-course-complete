# Unit 11 — Clustering & Dimensionality Reduction

**Level 2 · Unit 11 · Est. 8 h · Prerequisites: Unit 10**

## Overview

Everything so far had labels. This unit works without them: find structure in data
(clustering) and compress it faithfully (dimensionality reduction). These tools matter
for exploration, segmentation, preprocessing, and visualization — and they fail in
characteristic ways that you will see directly: k-means imposing round clusters,
DBSCAN noise, and 2D projections that lie. The lab uses three datasets you already
know (wine, moons, digits) and prints quantitative checks (inertia, silhouette,
adjusted Rand index, explained variance, reconstruction error) instead of eyeballing.

## Learning objectives

- Motivate unsupervised learning and state what "good" clustering means without labels.
- Trace the k-means loop and choose `k` with the elbow heuristic and silhouette score.
- Measure cluster-vs-truth agreement with adjusted Rand index.
- Explain DBSCAN's density logic and tune `eps`/`min_samples` on non-convex shapes.
- Derive PCA: covariance, eigenvectors, explained variance ratio, reconstruction.
- Position t-SNE/UMAP as visualization tools, not model inputs.
- Standardize features before any distance- or variance-based method.

## Theory

**Unsupervised motivation.** Labels are expensive; structure is free. Clustering
aims for groups that are dense internally and far apart externally, so it is useful
for segmentation, anomaly spotting, and initializing other methods. Evaluation has
two modes: internal (silhouette, inertia — no labels) and external (ARI, NMI — when
a ground truth happens to exist, as in teaching).

**k-means.** Alternate: (1) assign each point to its nearest centroid
`a_i = argmin_k ||x_i - c_k||^2`; (2) move each centroid to its members' mean. This
coordinate descent monotonically decreases inertia
`sum_i ||x_i - c_{a_i}||^2` to a local minimum, so initialization matters
(`n_init` restarts help; k-means++ spreads the initial centroids). Choosing `k`:
inertia always falls with larger k, so look for the *elbow* where gains flatten, and
check the **silhouette** `s(i) = (b_i - a_i) / max(a_i, b_i)` where `a_i` is the mean
distance to cluster-mates and `b_i` to the nearest foreign cluster — near 1 is tight
and separated, near 0 is overlapping, negative is misassigned.

**Hierarchical clustering.** Agglomerative merging from single points upward using a
linkage rule (single, complete, average, Ward). The dendrogram shows the merge order
and lets you cut at any number of clusters. O(n^2)-O(n^3) — fine for thousands of
rows, not millions.

**DBSCAN.** A point is a **core** point if at least `min_samples` neighbors lie
within radius `eps`. Core points within each other's eps-radius link up into
clusters; reachable non-core points join them; the rest are noise. Strengths:
arbitrary cluster shapes, no need to set k, explicit outlier label (-1).
Weaknesses: one global `eps` struggles with varying density, and results are very
sensitive to it — sweep it, as the lab does on `make_moons`.

**PCA.** Center the data, compute the covariance matrix `C = (1/n) X_c^T X_c`, and
take its eigenvectors `v_i` with eigenvalues `lambda_1 >= lambda_2 >= ...`. Each
eigenvector is a principal axis; `lambda_i / sum(lambda)` is that component's
**explained variance ratio**. Projecting onto the top-k components is the best
k-dimensional linear reconstruction in squared error. Useful questions: how many
components for 95% variance? What is the reconstruction MSE versus total pixel
variance? In the digits lab, ~29 of 64 components carry 95% of the variance.

**t-SNE / UMAP.** Nonlinear neighbors-preserving embeddings that make gorgeous 2D
maps and reveal local structure PCA misses. Rules of thumb: tune perplexity, never
cluster distances on the 2D map literally, and do not train models on the embedding
— these are visualization tools, not feature pipelines (unlike PCA, which is a
reversible transformer you can use as a pipeline step).

**Standardization.** k-means minimizes Euclidean distances and PCA maximizes variance,
so a feature measured in millimeters dominates one in meters. `StandardScaler` first,
fitted on training rows only, inside a pipeline when it feeds a downstream model.

## Lab walkthrough

`11-clustering-dimensionality-reduction.ipynb` (12 cells, ~20 min):

1. Load wine, standardize, and sweep k = 2..8: print inertia and silhouette per k,
   find the elbow at k = 3.
2. Fix k = 3, compute adjusted Rand index against the cultivar labels and print a
   cluster-vs-cultivar cross-tab (prints only — the labels are for checking, not fitting).
3. `make_moons` + `StandardScaler`: run DBSCAN over eps in {0.15, 0.2, 0.3, 0.45, 0.6};
   print cluster count, noise points, and ARI; compare against k-means on the same data.
4. PCA on digits: explained variance ratios of the first 10 components, the number of
   components needed for 95% variance, and reconstruction MSE vs pixel variance.
5. Project digits to 2 components and plot with matplotlib, colored by true digit.

## Tools

| Tool | Where it is used |
|---|---|
| sklearn `KMeans`, `DBSCAN` | clustering |
| sklearn `silhouette_score`, `adjusted_rand_score` | internal and external validation |
| sklearn `PCA` | explained variance, reconstruction, projection |
| sklearn datasets (`load_wine`, `load_digits`, `make_moons`) | lab data, all offline |
| matplotlib | the single 2D projection plot |

## Video lessons

| Lesson | Channel | Link / how to find |
|---|---|---|
| k-means clustering | StatQuest | https://www.youtube.com/watch?v=4b5d3muAWQ0 |
| PCA step-by-step | StatQuest | https://www.youtube.com/watch?v=FgakZw6K1QQ |
| t-SNE clearly explained | StatQuest | https://www.youtube.com/watch?v=NEaUSP4YerM |
| Hierarchical clustering (optional) | Channel: StatQuest — search: "Hierarchical Clustering clearly explained" | search on YouTube |

## Exercises

1. **Skip the scaler, pay the price** — Re-run the wine k-means sweep (k = 2..8) on raw, unstandardized features and compare inertia, silhouette, and ARI against the lab's standardized table. Identify which feature dominates the Euclidean distances and explain in two sentences why `StandardScaler` changed the answer.
2. **DBSCAN's other dial** — Fix `eps` at the lab's best value on `make_moons` and sweep `min_samples` in {2, 5, 10, 20}, reporting cluster count, noise points, and ARI for each. Compare this sensitivity with the `eps` sweep and state which parameter you would tune first on a new dataset, and why.
3. **Digits compression ladder** — With PCA on digits, find how many components carry 90% and 99% of the variance, reconstruct the images at each level, and compare reconstruction MSE against the lab's 95% figure. Then run `AgglomerativeClustering` (Ward linkage, 10 clusters) on the top-component projection and compare its ARI with the lab's k-means result.

Revisit [assessment.md](assessment.md) after attempting each exercise — its answer key shows the reasoning pattern expected.

## Project

Mini project: **Structure without labels** — spec in [`project/README.md`](project/README.md).
You will cluster wine and digits, justify your choice of k with two independent
criteria, quantify alignment with ground truth, and write a when-clustering-fails note.

## Assessment

Knowledge quiz (10 MCQs), three practical tasks, answer key, and grading rubric are in
[`assessment.md`](assessment.md). Pass mark: 70/100. Check off this unit in
[`progress/PROGRESS_TRACKER.md`](../../../progress/PROGRESS_TRACKER.md) when done.

## Files in this unit

- [README.md](README.md) — this overview and theory summary
- [11-clustering-dimensionality-reduction.ipynb](11-clustering-dimensionality-reduction.ipynb) — the hands-on lab, run top to bottom
- [assessment.md](assessment.md) — quiz, practicals, answer key, rubric
- [project/README.md](project/README.md) — "Structure without labels" project spec

## Further reading

- scikit-learn user guide — clustering and decomposition chapters: https://scikit-learn.org/stable/user_guide.html
- Channel: StatQuest — search: "StatQuest: Clustering Mean Shift, intuitively" (optional alternative methods)
- pandas docs (for reshaping before clustering): https://pandas.pydata.org/docs/
