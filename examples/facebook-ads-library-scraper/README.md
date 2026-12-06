# Facebook Ads Library Scraper - Meta Ads Spy

Scrape the Meta (Facebook & Instagram) Ad Library by keyword, brand or page: ad text, headline, call to action, landing URL, images, videos, advertiser, status and start/end dates. Filter by country, status and media type. No login.

**Run it on Apify:** https://apify.com/karioski/facebook-ads-library-scraper

Pay per result, no subscription, failed items are not charged.

## Example input

```json
{
  "searchQueries": [
    "nike"
  ],
  "maxAdsPerSearch": 30,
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
curl -X POST "https://api.apify.com/v2/acts/karioski~facebook-ads-library-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>"   -H "Content-Type: application/json"   -d @input.json
```
