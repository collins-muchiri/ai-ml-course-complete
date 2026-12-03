# Unit 14 — Time Series Forecasting

**Level 2 · Unit 14 · Est. 10 h · Prerequisites: Unit 13**

## Overview

Rows in a time series are not independent, so everything you know about validation
changes: you must predict the future from the past, never shuffle, and score against
time-ordered held-out windows. This unit builds the complete starter toolkit —
decomposition, naive baselines, classical ARIMA, and lag-feature machine learning
models — and drills the single most important habit: walk-forward validation. The lab
runs the full pipeline on the monthly AirPassengers series (with an offline synthetic
fallback) and repeats a compact version on sunspots, printing one honest metric table.

## Learning objectives

- Decompose a series into trend, seasonality, and residual (additive vs multiplicative).
- Judge stationarity and apply differencing at the concept level.
- Build and beat naive, seasonal-naive, rolling-mean, and drift baselines.
- Read ACF/PACF intuition and explain the ARIMA(p, d, q) parameter triple.
- Forecast with lag features + RandomForest using walk-forward (expanding window) validation.
- Report MAE, RMSE, and sMAPE on the same held-out window for all models.
- Name lookahead-leakage patterns specific to time series.

## Theory

**Components.** A series is often described as trend + seasonality + residual
(additive) or trend x seasonality x residual (multiplicative, when seasonal swings
grow with the level — like AirPassengers). `seasonal_decompose` estimates each part
with moving averages; inspecting them tells you what a model must capture.

**Stationarity and differencing.** A stationary series has constant mean/variance
over time; most classical models assume (approximate) stationarity. First
differencing `y_t - y_{t-1}` removes a linear trend; seasonal differencing
`y_t - y_{t-s}` removes a repeating pattern. Over-differencing adds variance —
difference only as much as needed (check with ACF decay and, formally, tests).

**Baselines first.** On a held-out tail, before any model:

- naive: `yhat(t) = y(t-1)`;
- seasonal-naive: `yhat(t) = y(t-s)` (the same point one period ago);
- rolling mean: `yhat(t) = mean(y(t-k..t-1))`;
- drift: extend the line through the first and last training points.

If your model cannot beat these, it is not adding value. In the lab, the
non-seasonal ARIMA(2,1,2) loses to seasonal-naive on AirPassengers — a memorable
lesson about matching the model to the signal.

**ACF/PACF intuition.** ACF at lag k correlates `y_t` with `y_{t-k}`; PACF is that
correlation after removing the effect of intermediate lags. Slowly decaying ACF
suggests differencing or an AR term; a spike at lag s in ACF suggests seasonal
structure. Formally picking p/d/q uses these plots plus information criteria (AIC/BIC).

**ARIMA(p, d, q).** AR(p): regress the (differenced) series on its own last p values.
I(d): difference d times for stationarity. MA(q): regress on the last q forecast
errors. ARIMA(2,1,2) in the lab: two autoregressive terms, one difference, two moving
average terms — with no seasonal part, which is exactly why it misses the yearly
cycle; SARIMA adds seasonal AR/MA/periodic-difference terms on top.

**Feature-based ML forecasting.** Turn forecasting into tabular regression: features
from the past only — lags (1, 2, 3, 12), rolling means shifted by one, month
sin/cos, flags — then fit RandomForest/boosting. These models capture nonlinear and
holiday-adjacent effects ARIMA cannot, at the cost of losing the clean statistical
guarantees and needing careful feature hygiene.

**Walk-forward validation.** For each point in the test window, train on all data up
to t-1 (expanding window) and predict t; slide forward. This mimics deployment.
Forbidden: random shuffling, fitting scalers/encoders on the whole series before the
split, using lag-0 information, or forecasting a multi-step horizon with features
built from future actuals. Every learned statistic must be past-only.

**Metrics.** MAE `mean(|y - yhat|)` — robust, in target units; RMSE
`sqrt(mean((y - yhat)^2))` — punishes large misses; sMAPE
`100 * mean(|y - yhat| / ((|y| + |yhat|)/2))` — scale-free, comparable across series.
Always compare all models on the identical test window; quote one primary metric.

## Lab walkthrough

`14-time-series-forecasting.ipynb` (12 cells, ~3 min):

1. Download AirPassengers CSV inside `try/except`; on any failure, generate a
   synthetic seasonal series with the same shape (trend x seasonal + noise) in-code.
2. `seasonal_decompose` (multiplicative if all values positive, else additive) and
   plot the four panels.
3. Baselines on the last 24 months: naive, seasonal-naive, rolling mean, drift —
   MAE/RMSE/sMAPE table.
4. ARIMA(2,1,2) on the training tail, 24-month forecast, scored into the same table;
   note that it must beat seasonal-naive to matter.
5. Lag-feature RandomForest (lags 1/2/3/12, rolling means 3/12 shifted, month sin/cos)
   with an expanding-window walk-forward loop over the test months.
6. Sunspots via `statsmodels.datasets.sunspots` (offline): yearly series, ~11-year
   cycle as the "season", same baselines plus the lag-feature forest; final combined
   metric table printed for both series.

## Tools

| Tool | Where it is used |
|---|---|
| statsmodels `seasonal_decompose`, `ARIMA` | decomposition, classical model |
| `statsmodels.datasets.sunspots` | offline second series |
| sklearn `RandomForestRegressor` | lag-feature ML forecaster |
| pandas date indexes, `shift`, `rolling` | lag/rolling feature construction |
| matplotlib | decomposition plot |

## Video lessons

| Lesson | Channel | Link / how to find |
|---|---|---|
| Forecasting: Principles and Practice (free book + videos) | Rob Hyndman | https://otexts.com/fpp3/ |
| Kaggle Time Series course (free) | Kaggle Learn | https://www.kaggle.com/learn/time-series |
| Time series overview | Channel: StatQuest — search: "time series forecasting" | search on YouTube |
| ACF/PACF intuition (optional) | Channel: StatQuest — search: "Autocorrelation function clearly explained" | search on YouTube |

## Exercises

1. **Baseline upgrades** — Add a 24-month rolling-mean baseline and a seasonal-drift baseline (seasonal-naive plus a fitted trend on the seasonal gaps) to the AirPassengers table on the same last-24-month window. Rank every baseline plus ARIMA and the lag-feature forest by sMAPE and confirm the lab's claim that seasonal-naive is hard to beat.
2. **Give ARIMA its seasons** — Fit `SARIMAX(order=(2, 1, 2), seasonal_order=(1, 1, 1, 12))` on the training tail, forecast 24 months, and add it to the metric table. In two sentences explain why it should beat the non-seasonal ARIMA(2,1,2), then check honestly whether it also beats seasonal-naive.
3. **Feature ablation walk-forward** — Retrain the lag-feature `RandomForestRegressor` with lags 1-3 only (drop lag 12, the rolling means, and month sin/cos) under the same expanding-window walk-forward protocol, scoring MAE, RMSE, and sMAPE on the identical window. Report what the seasonal features were worth and whether the simplified model still beats seasonal-naive.

Revisit [assessment.md](assessment.md) after attempting each exercise — its answer key shows the reasoning pattern expected.

## Project

Mini project: **Forecast a real series** — spec in [`project/README.md`](project/README.md).
You will pick sunspots or the synthetic seasonal series, build a baseline plus one ML
model with walk-forward validation, and write a forecast report with honest
backtesting.

## Assessment

Knowledge quiz (10 MCQs), three practical tasks, answer key, and grading rubric are in
[`assessment.md`](assessment.md). Pass mark: 70/100. Check off this unit in
[`progress/PROGRESS_TRACKER.md`](../../../progress/PROGRESS_TRACKER.md) when done.

## Files in this unit

- [README.md](README.md) — this overview and theory summary
- [14-time-series-forecasting.ipynb](14-time-series-forecasting.ipynb) — the hands-on lab, run top to bottom
- [assessment.md](assessment.md) — quiz, practicals, answer key, rubric
- [project/README.md](project/README.md) — "Forecast a real series" project spec

## Further reading

- Forecasting: Principles and Practice, 3rd ed. (free online): https://otexts.com/fpp3/
- statsmodels time-series docs (ARIMA, decomposition, datasets): https://www.statsmodels.org/stable/index.html
- pandas time-series user guide: https://pandas.pydata.org/docs/
