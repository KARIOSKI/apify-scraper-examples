# Vinted Scraper - Second-Hand Prices, Brands & Sizes

Scrape Vinted listings in 22 countries (France, UK, Germany, Spain, Italy, Poland...): title, brand, size, condition, price, price with buyer protection, favourites, photo and link. Search queries or your own filtered catalog URLs.

**Run it on Apify:** https://apify.com/karioski/vinted-scraper

Pay per result, no subscription, failed items are not charged.

## Example input

```json
{
  "searchQueries": [
    "nike air force"
  ],
  "maxItemsPerSearch": 50,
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
curl -X POST "https://api.apify.com/v2/acts/karioski~vinted-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>"   -H "Content-Type: application/json"   -d @input.json
```
