# LinkedIn Jobs Scraper - Salaries & Applicants

Scrape LinkedIn job postings without login: title, company, location, exact post date, salary when shown, applicants count, seniority, employment type, industries and full description. All filters: date, remote or hybrid, job type, level.

**Run it on Apify:** https://apify.com/karioski/linkedin-jobs-scraper

Pay per result, no subscription, failed items are not charged.

## Example input

```json
{
  "searchQueries": [
    "data engineer"
  ],
  "location": "Germany",
  "maxJobsPerSearch": 10,
  "proxyConfiguration": {
    "useApifyProxy": true,
    "apifyProxyGroups": [
      "RESIDENTIAL"
    ]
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
curl -X POST "https://api.apify.com/v2/acts/karioski~linkedin-jobs-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>"   -H "Content-Type: application/json"   -d @input.json
```
