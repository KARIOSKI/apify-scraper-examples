# Yahoo Finance Scraper - Stock Quotes, Statistics & History

Get Yahoo Finance data for stocks, ETFs, indexes, crypto and currencies: live price, change, volume, market cap, P/E, EPS, dividend, 52-week range, valuation and key statistics, company profile and executives, and daily/weekly/monthly price history.

**Run it on Apify:** https://apify.com/karioski/yahoo-finance-scraper

Pay per result, no subscription, failed items are not charged.

## Example input

```json
{
  "tickers": [
    "AAPL",
    "MSFT",
    "NVDA"
  ],
  "proxyConfiguration": {
    "useApifyProxy": true
  }
}
```

## Python

```bash
pip install apify-client
python run.py
```

## Node.js

```bash
npm install apify-client
node run.mjs
```

## cURL

```bash
curl -X POST "https://api.apify.com/v2/acts/karioski~yahoo-finance-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>"   -H "Content-Type: application/json"   -d @input.json
```
