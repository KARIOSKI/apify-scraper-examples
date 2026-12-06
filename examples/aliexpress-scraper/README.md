# AliExpress Scraper - Products, Prices, Orders & Ratings

Scrape AliExpress search results: product title, price, original price, discount, rating, number sold, free shipping, delivery time, Choice badge, launch date, images and links. Sort by orders, filter by price and ship-to country.

**Run it on Apify:** https://apify.com/karioski/aliexpress-scraper

Pay per result, no subscription, failed items are not charged.

## Example input

```json
{
  "searchQueries": [
    "wireless earbuds"
  ],
  "maxProductsPerSearch": 60,
  "proxyConfiguration": {
    "useApifyProxy": false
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
curl -X POST "https://api.apify.com/v2/acts/karioski~aliexpress-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>"   -H "Content-Type: application/json"   -d @input.json
```
