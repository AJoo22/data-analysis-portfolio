# Personal Finance Transaction Cleaning

Cleans and categorizes bank-transaction exports: parses dates, normalizes currency values, deduplicates rows, and assigns spending categories (Salary, Utility, Transfer, Family, etc.) from keyword matching, then visualizes credit/debit trends by month and category.

> **Note:** the CSV data in this folder has been anonymized — merchant descriptions and amounts are randomized and do not reflect real transactions. `convert_pdf.py` demonstrates converting a bank-statement PDF to CSV via the [pdftables.com](https://pdftables.com) API; it requires a `PDFTABLES_API_KEY` environment variable and does not include any real statements.

## Contents

- `FInance.csv` / `FInance_cleaned.csv` — anonymized transaction data (raw and cleaned/deduplicated)
- `data_cleaning.ipynb` — cleaning, categorization, and visualization pipeline
- `analysis.py` — quick script to load and inspect the raw data
- `convert_pdf.py` — example of converting a bank statement PDF to CSV

## Setup

```bash
pip install -r requirements.txt
```
