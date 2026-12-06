# Amazon Review Insights - Ratings, Customers Say & Aspects

Get Amazon review intelligence for any product without login: star rating, ratings count, 1-5 star distribution, Amazon's AI 'Customers say' summary and every review aspect with mentions, positive and negative counts. For product research, competitor analysis and listing optimization.

**Run it on Apify:** https://apify.com/karioski/amazon-reviews-scraper

Pay per result, no subscription, failed items are not charged.

## Example input

```json
{
  "products": [
    "B0D1XD1ZV3",
    "B07FZ8S74R"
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
curl -X POST "https://api.apify.com/v2/acts/karioski~amazon-reviews-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>"   -H "Content-Type: application/json"   -d @input.json
```
