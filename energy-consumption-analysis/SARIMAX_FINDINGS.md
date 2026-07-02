# SARIMAX Time Series Findings — Île-de-France Consumption

- Data loaded and filtered for the Île-de-France region: 176,784 rows before filtering, 3,683 rows after removing duplicate timestamps in the index.
- Augmented Dickey-Fuller test: statistic = -10.175, p-value = 6.93e-18 → the series is stationary.
- Model: SARIMA(1,1,1)x(1,1,1,12).
  - Log-likelihood: -26,571.292, AIC: 53,152.584, BIC: 53,183.605
  - Coefficients: AR(1) = -0.0310, MA(1) = 0.2051, seasonal AR(12) = -0.0383, seasonal MA(12) = -1.0000
- Historical prediction performance: RMSE = 407.09, R² = 0.9452 (the model explains ~94.5% of the variance in historical consumption).

**Conclusion:** the SARIMAX model fits the historical data well (high R²) and the series is confirmed stationary. Forecasting 36 months ahead is implemented in `sarimax_timeseries_model.py`; further tuning would be needed to validate long-range forecast accuracy against unseen future data.
