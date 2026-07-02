# Personal Budget & Cash Flow Tracker

Tracks monthly cash flow by income category (family, work, internship) and spending by category (rent, food, subscriptions, transport, entertainment), plus a simple investment/net-worth roll-up across currencies.

> **Note:** all monetary values and transaction descriptions in this folder's CSVs have been anonymized/randomized — this is not real financial data.

## Contents

- `budgetting2023.csv` — monthly cash flow and expenses by category (wide format, one column per month)
- `fichiers.csv` — cash flow aggregated by category, month-by-month
- `oct24.csv` — a monthly bank-transaction export (date, description, debit/credit)
- `analysis.py` — loads and cleans `budgetting2023.csv` (currency parsing, NaN handling)

## Setup

```bash
pip install -r requirements.txt
python analysis.py
```
