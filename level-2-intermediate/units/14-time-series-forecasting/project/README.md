# Unit 14 Project — Forecast a real series

## Goal

Run one complete forecasting engagement on a series you can fully explain: choose a
series, build baselines and one ML model, validate with walk-forward windows, and
write a backtesting report that would survive review by a skeptical data scientist.

## Dataset

Pick ONE primary series:

- **Sunspots** via `statsmodels.datasets.sunspots.load_pandas()` (yearly, 1749-2008,
  ~11-year cycle; fully offline — recommended).
- **The synthetic seasonal series from the Unit 14 notebook fallback** (monthly,
  trend x seasonality + noise) — regenerate it with the same code and document the
  generator.
- Optional stretch: any second series from statsmodels' bundled datasets.

## Requirements

- [ ] Load and describe the series: index type, frequency, length, and a plot of the
      raw series plus (if sensible) a `seasonal_decompose` view.
- [ ] Define the backtest protocol up front: test window length (at least 10-20% of
      the series), walk-forward expanding window, and your primary metric (MAE,
      RMSE, or sMAPE) with a one-line justification.
- [ ] Implement at least three baselines: naive, seasonal-naive (use the dominant
      cycle — 11 years for sunspots), and rolling mean; score them on the test window.
- [ ] Build one ML forecaster with lag/rolling/date features built from past values
      only (shifts >= 1); train with the same walk-forward loop
      (`random_state=42`).
- [ ] Print one metric table covering every model on the identical window, and
      explicitly state whether the ML model beat the best baseline.
- [ ] Run one leakage check: re-run the ML model with an unshifted rolling feature
      and report how much the score "improves" — then label that number as invalid.
- [ ] Write the forecast report (8-12 sentences): data description, protocol,
      results table interpretation, what the model got wrong (which windows), and
      what you would deploy — with reasons.
- [ ] All cells run top-to-bottom, seeds pinned, no fabricated URLs or external
      downloads.

## Deliverables

- One notebook (e.g. `project/forecast_a_real_series.ipynb`) containing everything.
- The metric table (baselines + ML model + the labeled invalid leakage run).
- The forecast report as a final markdown cell, with the deploy decision stated.

## Rubric

| Criterion | Points |
|---|---|
| Series described + decomposition/plot | 10 |
| Protocol defined up front with justified primary metric | 15 |
| Three baselines implemented and scored | 15 |
| ML forecaster with past-only features + walk-forward | 25 |
| Combined metric table + beat-the-baseline verdict | 15 |
| Leakage check run and correctly labeled | 10 |
| Forecast report quality (honest, specific, deploy decision) | 10 |
| **Total** | **100** |
