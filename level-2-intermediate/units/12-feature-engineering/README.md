# Unit 12 — Feature Engineering

**Level 2 · Unit 12 · Est. 8 h · Prerequisites: Unit 11**

## Overview

Models are commodities; features are leverage. This unit is about turning raw,
messy columns into numbers a model can learn from — encodings, scaling, missing-value
strategies, datetime and cyclical features, TF-IDF text features, interactions — and
about the discipline that keeps all of it honest: fitting every learned statistic on
training rows only, inside a `ColumnTransformer` + `Pipeline`. The lab builds a
deliberately messy dataset in-cell and ends with a leakage demo showing exactly what
preprocessing-outside-the-pipeline costs you.

## Learning objectives

- Choose between one-hot, ordinal, frequency, and target encoding by cardinality
  and ordering semantics.
- Pick a scaler (Standard/MinMax/Robust) and justify it per feature behavior.
- Handle missing values deliberately (median/most-frequent imputation inside pipelines).
- Engineer datetime features, including cyclical sin/cos encodings.
- Vectorize short text with TF-IDF inside a ColumnTransformer.
- Assemble mixed-type preprocessing with `ColumnTransformer` and a `Pipeline`.
- Name common leakage patterns and prevent them with split-first discipline.

## Theory

**Feature types.** Numeric (continuous, counts), categorical nominal (city — no
order), categorical ordinal (t-shirt size — real order), datetime, text, identifiers
(user id — high cardinality, not informative by value). Different types need
different treatment, which is exactly what `ColumnTransformer` encodes.

**Encoding categoricals.** One-hot: one binary column per category — correct default
for nominal, low-cardinality columns; explodes for thousands of categories.
Ordinal: compact but imposes an order that linear models will misuse unless it is
real. Frequency encoding: map each category to its occurrence count — great for
high-cardinality ids, but compute the counts on training rows only. Target encoding:
map category to mean target of that category — powerful for high-cardinality data
and dangerous: computed on all rows it smuggles the target into features (the
cardinality-too-high-for-one-hot + leakage trap). It must be computed per fold
(out-of-fold), never globally.

**Scaling.** `StandardScaler` (mean 0, variance 1) for most linear/KNN/PCA paths;
`MinMaxScaler` to [0, 1] when a bounded range matters (images, neural nets with
bounded activations); `RobustScaler` (median/IQR) when outliers would poison mean/std.
Trees and their ensembles do not need scaling — splits are order-based.

**Missing values.** Simple, honest strategies: numeric median (robust to skew),
categorical most-frequent or a constant "missing" category, or models with native
NaN support (HistGradientBoosting). Add a boolean "was missing" indicator when
missingness itself is informative. The imputer must be fitted on training rows only
— a median computed on train+test is leakage.

**Datetime features.** Never feed a raw timestamp. Extract year, month, day-of-week,
hour, is-weekend, days-since-event, and encode cyclic parts as
`sin(2*pi*m/12), cos(2*pi*m/12)` so December and January are neighbors, not poles
apart. Beware future information: features like "days until promo" require the promo
calendar to be known at prediction time.

**Text features.** TF-IDF weights term frequency against document frequency:
`tfidf(t, d) = tf(t, d) * log(N / df(t))` — common words are down-weighted, distinctive
words up-weighted. `TfidfVectorizer` (with `max_features`, `ngram_range`) slots
directly into a `ColumnTransformer` for short-text columns.

**Interactions and binning.** PolynomialFeatures/ratio features let linear models
express curvature and interaction; binning (KBinsDiscretizer or manual cut) trades
resolution for robustness. Add interactions only with a reason (domain or residual
analysis), not wholesale.

**Feature selection.** Score features with `mutual_info_classif` (nonlinear
dependency), model importances (Units 09-10), or correlation filters; drop
near-zero-variance and duplicated columns. Always select inside the CV loop, not
before — selection on all rows is selection leakage.

**Leakage checklist.** (1) Scaling/imputing/encoding fitted before the split;
(2) target-derived features (target encoding, aggregation of the target); (3)
datetime features using future knowledge; (4) feature selection on the full dataset;
(5) duplicated rows across train/test; (6) tuning on the test set. Pipelines +
`cross_val_score` prevent most of these by construction.

## Lab walkthrough

`12-feature-engineering.ipynb` (12 cells, ~25 min):

1. Build a messy 400-row DataFrame in-cell: numeric with NaNs, low-cardinality city,
   high-cardinality user id, daily dates, short review texts, and a learnable binary
   target (seed 42).
2. Demo one-hot vs ordinal encoding and compare Standard/MinMax/Robust scalers.
3. Split FIRST, then engineer: frequency-encode user_id from train counts (unseen
   users map to 0), extract year/month/day-of-week plus month sin/cos.
4. `ColumnTransformer` pipeline v1 (impute + scale numerics, impute + one-hot city)
   into `LogisticRegression`; report test accuracy and 5-fold CV.
5. Pipeline v2 adds TF-IDF on the review column; report accuracy and the ablation
   delta versus v1.
6. Leakage demo: fit imputer/scaler/one-hot on ALL rows (train+test) and compare that
   test accuracy against the clean pipeline version.

## Tools

| Tool | Where it is used |
|---|---|
| sklearn `ColumnTransformer`, `Pipeline` | mixed-type preprocessing, leakage safety |
| `SimpleImputer`, `StandardScaler`, `OneHotEncoder`, `OrdinalEncoder` | core transforms |
| `TfidfVectorizer` | text features |
| `cross_val_score` | honest evaluation of engineered pipelines |
| pandas / numpy / matplotlib | data building and checks |

## Video lessons

| Lesson | Channel | Link / how to find |
|---|---|---|
| Machine Learning for Everybody (full course, feature chapters) | freeCodeCamp | https://www.youtube.com/watch?v=i_LwzRVP7bg |
| One Hot Encoding | Channel: StatQuest — search: "One Hot Encoding clearly explained" | search on YouTube |
| scikit-learn preprocessing + pipeline docs | scikit-learn | https://scikit-learn.org/stable/user_guide.html |

## Exercises

1. **Missingness indicators** — Extend pipeline v1 with `SimpleImputer(add_indicator=True)` on the numeric branch and report the change in test accuracy and 5-fold CV versus the lab's version. Write one sentence on when a "was missing" flag adds more signal than a smarter imputation value.
2. **Native-NaN model** — Build pipeline v1b that drops the imputer, keeps the scaler and one-hot city branch, and feeds the still-missing numeric features to `HistGradientBoostingClassifier`, which handles NaNs natively. Compare test accuracy and CV against pipelines v1 and v2, and note whether TF-IDF still adds value on top of the stronger model.
3. **Leakage forensics** — Re-run the lab's leakage demo on pipeline v2 by fitting the `TfidfVectorizer` and every transform on all rows, and quantify the accuracy delta versus the clean pipeline. Then add one extra leakage pattern from the theory checklist (e.g., duplicated rows across the split) to the demo and show its effect.

Revisit [assessment.md](assessment.md) after attempting each exercise — its answer key shows the reasoning pattern expected.

## Project

Mini project: **Feature foundry** — spec in [`project/README.md`](project/README.md).
You will engineer features for a Titanic-style tabular task from a synthetic in-code
dataset or seaborn's penguins, ship one reproducible pipeline, and produce an
ablation table of features added vs CV score.

## Assessment

Knowledge quiz (10 MCQs), three practical tasks, answer key, and grading rubric are in
[`assessment.md`](assessment.md). Pass mark: 70/100. Check off this unit in
[`progress/PROGRESS_TRACKER.md`](../../../progress/PROGRESS_TRACKER.md) when done.

## Files in this unit

- [README.md](README.md) — this overview and theory summary
- [12-feature-engineering.ipynb](12-feature-engineering.ipynb) — the hands-on lab, run top to bottom
- [assessment.md](assessment.md) — quiz, practicals, answer key, rubric
- [project/README.md](project/README.md) — "Feature foundry" project spec

## Further reading

- scikit-learn user guide (preprocessing, imputation, pipelines): https://scikit-learn.org/stable/user_guide.html
- pandas docs (datetime accessors, merge/fillna patterns): https://pandas.pydata.org/docs/
- Channel: StatQuest — search: "TF-IDF clearly explained" (optional text deep dive)
