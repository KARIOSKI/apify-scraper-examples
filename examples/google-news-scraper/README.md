# Google News Scraper - Articles, Sources & Full Text

Scrape Google News by keyword or topic in any country and language: titles, sources, publish dates, related coverage, plus Bing News direct article links, images and optional full article text. For media monitoring, PR, market research and AI datasets.

**Run it on Apify:** https://apify.com/karioski/google-news-scraper

Pay per result, no subscription, failed items are not charged.

## Example input

```json
{
  "queries": [
    "electric vehicles"
  ]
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
curl -X POST "https://api.apify.com/v2/acts/karioski~google-news-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>"   -H "Content-Type: application/json"   -d @input.json
```
