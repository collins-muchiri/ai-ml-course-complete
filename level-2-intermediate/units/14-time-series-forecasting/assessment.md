# Unit 14 , Assessment

## Knowledge quiz

Each question is worth 4 points (10 x 4 = 40).

**Q1. Multiplicative decomposition is appropriate when:**
- A. Seasonal swings shrink as the level rises
- B. Seasonal swings grow proportionally with the level
- C. The series is already stationary
- D. There is no trend

**Q2. First differencing a series primarily removes:**
- A. Seasonality
- B. A linear trend
- C. Noise
- D. Autocorrelation at lag 12

**Q3. The seasonal-naive baseline for monthly data predicts:**
- A. Yesterday's value
- B. The value from the same month one year ago
- C. The 12-month rolling mean
- D. A straight-line trend extrapolation

**Q4. In ARIMA(p, d, q), the d term means:**
- A. Number of autoregressive lags
- B. How many times the series is differenced
- C. Number of moving-average terms
- D. Forecast horizon

**Q5. A slowly decaying ACF suggests:**
- A. White noise
- B. Non-stationarity (consider differencing) or a strong AR component
- C. Seasonality at lag 12 only
- D. Nothing at all

**Q6. Walk-forward (expanding window) validation means:**
- A. K-fold CV with shuffled folds
- B. For each test point, train on all data up to t-1 and predict t, sliding forward
- C. Train once on the full series and predict the future
- D. Rolling a die for the train/test split

**Q7. Which is lookahead leakage?**
- A. Using `shift(1)` to build lag features
- B. Using `rolling(12).mean()` without shifting as a feature for time t
- C. Splitting the last 24 months as a test tail
- D. Pinning random_state=42

**Q8. sMAPE is useful because it:**
- A. Is in the target's units
- B. Is scale-free, so series with different magnitudes compare
- C. Punishes large errors more than RMSE
- D. Ignores the forecast direction

**Q9. In the lab, non-seasonal ARIMA(2,1,2) underperformed seasonal-naive on
AirPassengers because:**
- A. ARIMA cannot model trend
- B. It has no seasonal terms, so it cannot capture the yearly cycle
- C. ARIMA requires GPU acceleration
- D. The order was wrong by definition

**Q10. For lag-feature ML forecasting, features must be built from:**
- A. The full series including the future
- B. Past values only (shifts of 1 or more)
- C. Future values of the target
- D. The test window itself

## Practical tasks

**P1. Baseline tournament (15 points).** On AirPassengers (or the synthetic fallback
if offline), hold out the last 24 months. Implement naive, seasonal-naive (12),
rolling mean (12), and drift baselines; report MAE, RMSE, and sMAPE for each in one
table. State the winner and in one sentence why it beats the others on this series.

**P2. ARIMA order probe (15 points).** Fit statsmodels ARIMA on the training tail
with orders (1,1,0), (2,1,2), and (0,1,1) (`random_state`/deterministic; suppress
convergence chatter with `warnings`). Report the 24-month test MAE for each, and
answer: does any non-seasonal order beat seasonal-naive? What does that tell you
about where the signal lives?

**P3. Leakage hunt (15 points).** The snippet below has three time-series bugs.
Identify each and write the corrected line(s):

```python
X['roll_mean'] = series.rolling(12).mean()      # feature for time t
train, test = series.sample(frac=0.8), series.drop(train.index)
model.fit(X_train_full, y_train_full)          # fitted on all rows, then split
```

Explain in one sentence per bug why it inflates backtest scores.

## Answer key

Quiz: 1-B, 2-B, 3-B, 4-B, 5-B, 6-B, 7-B, 8-B, 9-B, 10-B.
- 1-B: multiplicative fits amplitude that scales with level (like AirPassengers).
- 2-B: y_t - y_{t-1} cancels a linear trend.
- 3-B: seasonal-naive copies the value one full period back.
- 4-B: I(d) is the differencing order.
- 5-B: slowly decaying autocorrelation signals trending/non-stationary structure.
- 6-B: expanding-window retraining per test step mimics deployment.
- 7-B: an unshifted rolling mean includes y_t itself , the answer leaks into the feature.
- 8-B: sMAPE normalizes by the average magnitude of y and yhat.
- 9-B: without seasonal terms the model cannot repeat the 12-month pattern.
- 10-B: features may only use information available before time t.

Practical answers: P1 on AirPassengers, drift usually wins the tail window because
the series trends strongly upward; seasonal-naive is best on flatter seasonal series.
P2 all three non-seasonal orders typically trail seasonal-naive (their MAEs land in
the same band as the lab's ~69 MAE); the signal lives in the seasonal component.
P3 bugs: (1) unshifted rolling mean includes y_t , use `.shift(1)` after rolling;
(2) random `sample` shuffles time , split on position (e.g., last 20% as test tail);
(3) the model is fitted on all rows before splitting , fit only on the training
window (and refit during walk-forward).

## Grading rubric

| Component | Points | What earns full marks |
|---|---|---|
| Knowledge quiz | 40 | 8+ correct with verified reasoning |
| Practical 1 , baseline tournament | 15 | 4 baselines, 3 metrics, justified winner |
| Practical 2 , ARIMA order probe | 15 | 3 orders fit, MAE compared, correct conclusion |
| Practical 3 , leakage hunt | 15 | all three bugs found with fixes |
| Code quality | 15 | no leakage, seed 42, runs top-to-bottom, honest metrics |
| **Total** | **100** | **pass >= 70** |
