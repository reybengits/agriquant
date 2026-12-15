# agriquant: Agricultural Commodity Price Forecasting & Risk System

Quantitative modelling of wheat, soybean and sugar prices (SARIMA, GARCH, Monte Carlo, VaR backtesting) to help farmers understand price risk.

## Status
- [x] Step 0: setup + data download
- [x] Step 1: returns EDA + roll-artifact cleaning
- [ ] Step 2: stationarity, ACF/PACF
- [ ] Step 3: SARIMA walk-forward
- [ ] Step 4: GARCH
- [ ] Step 5: Monte Carlo
- [ ] Step 6: VaR + backtests

## Step 1 findings

| | Wheat | Soybean | Sugar |
|---|---|---|---|
| Annualized vol (raw → cleaned) | 31.3% → 30.4% | 21.3% → 20.1% | 30.7% → 29.2% |
| Excess kurtosis (raw → cleaned) | 4.08 → 4.55 | 6.21 → 2.17 | 2.71 → 2.17 |
| Skew (raw → cleaned) | 0.42 → 0.38 | -0.78 → -0.11 | -0.14 → -0.12 |
| Roll days zeroed | 84 | 15 | 68 |

- Yahoo continuous futures (`ZW=F`, `ZS=F`, `SB=F`) contain contract-roll artifacts, found by clustering of extreme returns on calendar dates.
- Soybean: 15 mid-month days (mostly 2013, 2014, 2022 drops) caused most of its kurtosis and negative skew.
- Sugar: extreme moves clustered on the first trading day of Mar/May/Jul/Oct.
- Wheat: roll days had about 2x normal absolute return and 70% were positive; a placebo window showed no such effect. Wheat's fat tails survive cleaning and come from Feb-Mar 2022 (Ukraine).

## Cleaning rules

| Commodity | Rule |
|---|---|
| Wheat | First trading day on/after the 15th in Mar/May/Jul/Sep/Dec |
| Soybean | Days 13-17 in May/Jul/Aug/Sep with return above 3σ of the prior 60 days |
| Sugar | First trading day of Mar/May/Jul/Oct |

Rules are heuristics and may zero some real shocks. Proper fix: spot prices or back-adjusted futures.

## How to run

```
pip install -r requirements.txt
python src/download_data.py
```

Then run the notebooks in `notebooks/` in order.