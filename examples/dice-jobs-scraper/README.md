# Dice Jobs Scraper - US Tech Jobs, Skills & Salaries

Scrape Dice.com, the top US tech job board: title, company, location, remote/hybrid, employment type (contract, full-time, C2C), salary, Easy Apply and posting date. Optional full description with skills, city, state and ZIP.

**Run it on Apify:** https://apify.com/karioski/dice-jobs-scraper

Pay per result, no subscription, failed items are not charged.

## Example input

```json
{
  "keywords": [
    "python developer"
  ],
  "maxJobsPerSearch": 20,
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
curl -X POST "https://api.apify.com/v2/acts/karioski~dice-jobs-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>"   -H "Content-Type: application/json"   -d @input.json
```
