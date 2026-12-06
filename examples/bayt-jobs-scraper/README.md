# Bayt Jobs Scraper - Gulf & Middle East Jobs

Scrape Bayt.com, the leading job site of the Middle East: jobs in UAE, Saudi Arabia, Qatar, Kuwait, Egypt and more with company, city, summary and posting date. Optional full description, salary, experience, education and expiry date.

**Run it on Apify:** https://apify.com/karioski/bayt-jobs-scraper

Pay per result, no subscription, failed items are not charged.

## Example input

```json
{
  "keywords": [
    "accountant"
  ],
  "countries": [
    "uae",
    "saudi-arabia"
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
curl -X POST "https://api.apify.com/v2/acts/karioski~bayt-jobs-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>"   -H "Content-Type: application/json"   -d @input.json
```
