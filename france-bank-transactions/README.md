# Bank Statement PDF Extraction & Transaction Analysis

Extracts transaction tables from bank-statement PDFs with `pdfplumber`, consolidates them into a single CSV, cleans/deduplicates the data, and visualizes credit/debit totals over time.

> **Note:** the CSVs in this folder have been anonymized — merchant descriptions, names, and amounts are randomized and do not reflect real transactions. The original bank-statement PDFs are not included; drop your own PDFs into `pdf_files/` to run the extraction step in `pdf_extraction_and_analysis.ipynb`.

## Contents

- `filtered_data.csv` / `filtered_data_fixed.csv` — anonymized transaction data extracted from statements
- `pdf_extraction_and_analysis.ipynb` — PDF table extraction, cleaning, and Crédit/Débit visualization
- `analysis.py` — quick script to load the cleaned data and print debit/credit totals

## Setup

```bash
pip install -r requirements.txt
```
