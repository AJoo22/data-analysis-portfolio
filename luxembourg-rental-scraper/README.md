# Luxembourg Rental Property Scraper & Analysis

Scrapes rental listing data (price, location, surface area) from [athome.lu](https://www.athome.lu) and analyzes price/surface distributions and listing counts by location.

Data is public listing information (price, location, surface area) — no owner or tenant personal data is collected.

## Contents

- `scrape_listings.py` — scrapes listing pages and saves results to `luxembourg_properties.csv`
- `analysis.py` — cleans price/surface columns and plots price distribution, surface distribution, and properties by location
- `properties.csv` / `luxembourg_properties.csv` — sample scraped datasets

## Setup

```bash
pip install -r requirements.txt
python scrape_listings.py
python analysis.py
```
