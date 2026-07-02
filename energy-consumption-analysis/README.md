# Energy Consumption & Production Analysis (France)

Exploratory analysis, visualization, and forecasting on the French national grid operator (RTE) "eco2mix" regional open dataset — electricity consumption and production by region and by energy source.

A polished, deployed version of this analysis is available as a Streamlit app: [energie-app](https://github.com/AJoo22/energie-app).

## Dataset

Public dataset: [RTE éCO2mix régional](https://www.rte-france.com/eco2mix) — regional consumption and production data by energy source.

This repo does not include the raw CSV (it's ~300MB). Download it and place it at `data/eco2mix-regional-cons-def.csv` before running any script.

## Contents

- `consumption_by_region.py` — bar + pie charts of total consumption by region
- `production_mix_pie_chart.py` — pie chart of total production by energy source
- `production_by_region_analysis.py` — stacked bar chart of production by source per region, plus summary statistics (dominant source, renewables share, mean/median production)
- `monthly_production_histogram.py` — distribution of production/consumption values
- `production_consumption_timeseries.py` — production vs. consumption over time
- `linear_regression_model.py` — predicts consumption from production-mix and TCO (taux de couverture) features using linear regression
- `sarimax_timeseries_model.py` — SARIMAX forecasting model for Île-de-France consumption; see `SARIMAX_FINDINGS.md` for results
- `exploratory_analysis.ipynb` — exploratory notebook
- `regression_models_comparison.ipynb` — comparison of regression models (Ridge, Lasso, Random Forest, Gradient Boosting)

## Setup

```bash
pip install -r requirements.txt
```
