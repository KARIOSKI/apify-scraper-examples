# Amazon Scraper - Prices, BSR & Sales Volume

Scrape Amazon products from search, category and product pages on 20 marketplaces: price, list price, discount, rating, reviews, monthly sales signal as a number, Best Sellers Rank, seller, specs, images and variants. For FBA research and price monitoring.

**Run it on Apify:** https://apify.com/karioski/amazon-scraper

Pay per result, no subscription, failed items are not charged.

## Example input

```json
{
  "searchQueries": [
    "wireless earbuds"
  ],
  "maxItemsPerSearch": 10,
  "proxyConfiguration": {
    "useApifyProxy": true,
    "apifyProxyGroups": [
      "RESIDENTIAL"
    ],
    "apifyProxyCountry": "US"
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
curl -X POST "https://api.apify.com/v2/acts/karioski~amazon-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>"   -H "Content-Type: application/json"   -d @input.json
```
