# OLX Scraper - Poland, Portugal, Romania, Bulgaria & More

Scrape OLX classifieds in Poland, Portugal, Romania, Bulgaria, Ukraine, Kazakhstan and Uzbekistan: title, price, currency, condition, all parameters, full description, city and coordinates, dates, business seller, delivery and photos.

**Run it on Apify:** https://apify.com/karioski/olx-scraper

Pay per result, no subscription, failed items are not charged.

## Example input

```json
{
  "searchQueries": [
    "iphone 13"
  ],
  "maxListingsPerSearch": 50,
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
curl -X POST "https://api.apify.com/v2/acts/karioski~olx-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>"   -H "Content-Type: application/json"   -d @input.json
```
