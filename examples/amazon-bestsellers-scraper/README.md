# Amazon Best Sellers Scraper - Top 100, New Releases & Movers

Scrape Amazon Best Sellers, New Releases, Movers & Shakers, Most Wished For and Most Gifted lists for any category and 20+ marketplaces: rank, ASIN, title, price, rating, reviews and image, with subcategory crawling. For product research and dropshipping.

**Run it on Apify:** https://apify.com/karioski/amazon-bestsellers-scraper

Pay per result, no subscription, failed items are not charged.

## Example input

```json
{
  "categories": [
    "electronics"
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
curl -X POST "https://api.apify.com/v2/acts/karioski~amazon-bestsellers-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>"   -H "Content-Type: application/json"   -d @input.json
```
