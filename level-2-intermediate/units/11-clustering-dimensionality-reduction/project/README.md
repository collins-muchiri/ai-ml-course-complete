# Unit 11 Project , Structure without labels

## Goal

Do a complete unsupervised analysis the way you would present it to a stakeholder:
cluster two datasets, justify every parameter, quantify how well discovered structure
matches hidden truth (as a sanity check only), and write honest notes about when the
methods break.

## Dataset

- **wine** , `load_wine` (178 rows, 13 features, 3 cultivars as a hidden check).
- **digits** , `load_digits` (1797 rows, 64 features, 10 digit labels as a hidden check).
- Optional stretch: `make_blobs` with unequal cluster sizes to demonstrate k-means bias.

## Requirements

- [ ] Standardize features before clustering and before PCA; state why in a markdown
      cell.
- [ ] For wine: sweep k = 2..8 and justify your k with BOTH the elbow (inertia) and
      the silhouette score; print the full table.
- [ ] For digits: cluster with k = 10; report inertia, mean silhouette, and
      adjusted Rand index vs true digits; print a cluster-vs-digit cross-tab and
      identify the two most-confused digit pairs.
- [ ] For digits: fit PCA, report the number of components for 90% and 95% variance,
      and show a 2-component matplotlib scatter colored by digit.
- [ ] Add one DBSCAN run on either dataset (standardized), report clusters + noise
      count, and comment on whether density clustering suits that data.
- [ ] Write a "when clustering fails" note (6-10 sentences) covering: scale errors,
      wrong k, non-convex shapes, varying density, and 2D-plot over-interpretation ,
      reference at least two numbers from your own runs.
- [ ] All cells run top-to-bottom with `np.random.seed(42)` / `random_state=42`;
      ground-truth labels are used ONLY for evaluation, never for fitting.

## Deliverables

- One notebook (e.g. `project/structure_without_labels.ipynb`) with the full analysis.
- The k-selection table, ARI results, cross-tab, and PCA summary printed.
- The when-clustering-fails note as a final markdown cell.
- A short limitations paragraph (what a practitioner would question next).

## Rubric

| Criterion | Points |
|---|---|
| Standardization + justification | 10 |
| Wine k-selection with two criteria and full table | 20 |
| Digits k = 10 analysis with ARI and cross-tab | 20 |
| PCA variance report + 2D scatter | 15 |
| DBSCAN run with interpretation | 10 |
| When-clustering-fails note tied to your numbers | 15 |
| Reproducibility (seeds, runs clean top-to-bottom) | 10 |
| **Total** | **100** |
