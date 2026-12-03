# Unit 12 — Assessment

## Knowledge quiz

Each question is worth 4 points (10 x 4 = 40).

**Q1. For a nominal categorical column with 5 categories in a linear model, the
default safe encoding is:**
- A. Ordinal integers 0-4
- B. One-hot with dropped or all categories (handle_unknown set)
- C. Target encoding
- D. Leave as strings

**Q2. The core danger of target encoding is:**
- A. It creates too many columns
- B. Computing it on all rows leaks target information into features
- C. It only works for numeric targets
- D. It cannot handle missing values

**Q3. For a high-cardinality id column (50,000 users), the most practical encoding
taught in this unit is:**
- A. One-hot all users
- B. Frequency encoding computed on training rows only
- C. Drop the column, always
- D. Integer hash as a numeric value

**Q4. `RobustScaler` is preferred over `StandardScaler` when:**
- A. Features are one-hot encoded
- B. Outliers would distort mean and standard deviation
- C. The model is a random forest
- D. Data has no missing values

**Q5. Which datetime feature set avoids the artificial "December is far from
January" problem?**
- A. month as an integer 1-12
- B. month as sin and cos of 2*pi*month/12
- C. day-of-year only
- D. Raw timestamp

**Q6. TF-IDF down-weights terms that:**
- A. Appear rarely in the corpus
- B. Appear in almost every document (high document frequency)
- C. Are long
- D. Are uppercase

**Q7. The lab's pipeline put imputation and scaling inside `Pipeline`/`ColumnTransformer`
primarily to:**
- A. Make code shorter
- B. Ensure every fitted statistic comes only from training rows in each CV fold
- C. Speed up LogisticRegression
- D. Avoid one-hot encoding

**Q8. Which is a leakage pattern?**
- A. `cross_val_score` on a pipeline containing the scaler
- B. Fitting `StandardScaler` on train+test before splitting model fitting
- C. One-hot encoding with `handle_unknown='ignore'`
- D. Using `random_state=42`

**Q9. `mutual_info_classif` is useful for feature selection because it:**
- A. Measures linear correlation only
- B. Captures nonlinear dependence between each feature and the target
- C. Requires a fitted model
- D. Works on raw strings

**Q10. Cyclical hour-of-day for an hourly dataset is best encoded as:**
- A. hour 0-23 integer
- B. sin/cos of 2*pi*hour/24
- C. hour/24 percentile bin
- D. AM/PM flag only

## Practical tasks

**P1. Encoder triage (15 points).** Given columns `city` (12 values), `tshirt_size`
(S/M/L), `user_id` (40,000 values), and `signup_date`: state the encoding (or feature
set) you would use for each, the reason, and for `tshirt_size` whether ordinal is
safe and why. One table, 4 rows, no code required.

**P2. Pipeline build (15 points).** Recreate the lab's messy-dataset workflow but
replace the LogisticRegression with `HistGradientBoostingClassifier`. Note: trees do
not need scaling — decide whether to keep the scaler, keep the imputer (or rely on
native NaN support), and one-hot or ordinal-encode `city`. Report test accuracy and
5-fold CV mean, and explain your preprocessing choices in 3-4 sentences.

**P3. Leakage quantification (15 points).** Start from the lab's leakage demo. Make
the leak worse: also fit the one-hot encoder on all rows and add a feature computed
from all rows (e.g., `num1` median-imputed globally). Compare test accuracy of the
stronger leak vs the clean pipeline, and report the direction of the difference.
Then answer: why can a *single* split make leakage look harmless, while repeated CV
compounds it?

## Answer key

Quiz: 1-B, 2-B, 3-B, 4-B, 5-B, 6-B, 7-B, 8-B, 9-B, 10-B.
- 1-B: nominal categories have no order; one-hot avoids inventing one.
- 2-B: target means computed on all rows smuggle the label into the features.
- 3-B: frequency encoding is compact and safe when fitted on train rows only.
- 4-B: RobustScaler uses median/IQR, so outliers do not distort the statistics.
- 5-B: sin/cos places months on a circle where December and January are adjacent.
- 6-B: IDF divides by document frequency, shrinking ubiquitous words.
- 7-B: pipeline-internal fitting re-fits transforms per fold, preventing leakage.
- 8-B: fitting preprocessing on train+test exposes test statistics to training.
- 9-B: mutual information detects any (also nonlinear) dependency.
- 10-B: hours live on a 24-hour circle; sin/cos encodes adjacency correctly.

Practical answers: P1 city = one-hot (low-cardinality nominal); tshirt_size = ordinal
(real order, safe to encode S<M<L); user_id = frequency encoding from train counts
(or out-of-fold target encoding); signup_date = year/month/dayofweek + sin/cos parts.
P2 expect accuracy similar to lab (~0.75-0.85); trees tolerate unscaled features and
NaNs natively, so dropping the scaler is fine, but keeping the pipeline still protects
the encoding. P3 the stronger leak typically scores equal or slightly higher on the
single split — that is exactly the trap; under repeated CV the leak inflates every
fold because test statistics contaminate each fold's training representation.

## Grading rubric

| Component | Points | What earns full marks |
|---|---|---|
| Knowledge quiz | 40 | 8+ correct with verified reasoning |
| Practical 1 — encoder triage | 15 | correct choice + reason per column |
| Practical 2 — tree pipeline | 15 | working pipeline, justified preprocessing choices |
| Practical 3 — leakage quantification | 15 | comparison done, direction + CV reasoning correct |
| Code quality | 15 | seed 42, comments, split-first order, runs top-to-bottom |
| **Total** | **100** | **pass >= 70** |
