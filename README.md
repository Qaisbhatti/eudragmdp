# EudraGMDP

EU GMP / GDP compliance database.

## What this is

Python scraper that collects structured data from **EudraGMDP**. Pages are fetched, parsed, and written to a JSON/CSV dataset.

## Script

- `eudragmdp_scraper.py` — entry point.

Run:

```bash
python eudragmdp_scraper.py
```

You may need to `pip install` the libraries the script imports (requests / httpx / playwright / selenium / pandas / beautifulsoup4 — see the top of the script).

## Data

- `eudragmadp_data8.json` — scraped output (~0.1 MB).

## Status

Personal scraping project. Code is provided as-is.

## Notes

- This project was written for educational purposes.
- Respect the target site's `robots.txt` and terms of service before re-running.
