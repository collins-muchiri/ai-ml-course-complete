# Capstone I , House Prices: End-to-End Regression

**Level 1 capstone · Est. 15 h · Prerequisites: Units 01-08**

## Mission

Everything in Level 1 was a drill; this is the match. You will take one messy,
real dataset from raw CSV to a leaderboard submission, using every skill from
Units 01-08: Python and pandas for wrangling, matplotlib/seaborn for EDA,
scikit-learn Pipelines for features, Ridge/Lasso and a tree ensemble for
modeling, and rigorous cross-validation for honest reporting. The deliverable
is a submission file plus a report that would survive a code review.

## The dataset

- **House Prices , Advanced Regression Techniques** (Kaggle competition)
- Link: https://www.kaggle.com/c/house-prices-advanced-regression-techniques
- Free Kaggle account required. Download `train.csv` and `test.csv` into a
  local `data/` folder (already excluded by `.gitignore` , never commit it).
- Target: `SalePrice`. Metric: RMSE on log-transformed prices.

Download options:

```bash
# Option A: manual , download the two CSVs from the competition page into data/
# Option B: Kaggle CLI (free API token from kaggle.com/settings):
pip install kaggle
kaggle competitions download -c house-prices-advanced-regression-techniques -p data/
unzip data/house-prices-advanced-regression-techniques.zip -d data/
```

## Pipeline you must implement

1. **EDA** , shape, dtypes, missing-value map, target distribution, and the
   10 features most correlated with `SalePrice`. Write down 5 insights.
2. **Cleaning** , sensible missing-value strategy per column type; note which
   columns you drop and why.
3. **Feature engineering** , log-transform the target; encode categoricals
   (one-hot or ordinal); consider a few engineered features (total square
   footage, house age).
4. **Baseline first** , a model that predicts the median price. Every later
   model must beat this to count.
5. **Models** , Ridge and Lasso with `StandardScaler`, plus
   `RandomForestRegressor`. All inside Pipelines.
6. **Cross-validation** , 5-fold CV RMSE for every model; report mean ± std.
   Hyperparameters tuned on CV only.
7. **Blend (optional)** , average the top two models' log-price predictions.
8. **Submission** , produce `submission.csv` in the Kaggle format
   (`Id,SalePrice`) and submit. Fill in your score in the report.

## Deliverables

- `capstone.ipynb` , clean, top-to-bottom runnable, with markdown narrative.
- `submission.csv` , your Kaggle submission.
- `REPORT.md` , insights, decisions, CV results table, final public score,
  what you would try next.

## Rules

- The median baseline must appear and be beaten.
- No peeking: the test set is used exactly once, at the very end.
- Random seeds pinned (`random_state=42`); report must include CV numbers.
- Everything free: no paid tools, no external data.

## Where this leads

This capstone is the exact shape of Capstone II, where your model stops
being a notebook and becomes a product people can call over HTTP. Finish
this, log your completion in [`progress/PROGRESS_TRACKER.md`](../../progress/PROGRESS_TRACKER.md),
and move to Level 2.
