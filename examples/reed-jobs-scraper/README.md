# Reed Jobs Scraper - UK Jobs, Salaries & Companies

Scrape Reed.co.uk, the UK's biggest job board: title, company, location, salary range and period, contract type, remote/hybrid, category, posted and expiry dates, Easy Apply. Filters for salary, contract, hours, work mode and date. Optional full description.

**Run it on Apify:** https://apify.com/karioski/reed-jobs-scraper

Pay per result, no subscription, failed items are not charged.

## Example input

```json
{
  "keywords": [
    "data engineer"
  ],
  "location": "London",
  "maxJobsPerSearch": 25,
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
curl -X POST "https://api.apify.com/v2/acts/karioski~reed-jobs-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>"   -H "Content-Type: application/json"   -d @input.json
```
