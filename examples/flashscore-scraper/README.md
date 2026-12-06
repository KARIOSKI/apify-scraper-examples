# Flashscore Scraper - Live Scores, Results & Fixtures

Scrape Flashscore live scores, results and fixtures for football, tennis, basketball, hockey and 20+ sports: teams, score, period/set scores, status, start time, competition and match links. Daily all-sports mode or full season results by competition.

**Run it on Apify:** https://apify.com/karioski/flashscore-scraper

Pay per result, no subscription, failed items are not charged.

## Example input

```json
{
  "sports": [
    "football"
  ],
  "maxMatches": 200,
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
curl -X POST "https://api.apify.com/v2/acts/karioski~flashscore-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>"   -H "Content-Type: application/json"   -d @input.json
```
