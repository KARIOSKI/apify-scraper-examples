# Contact Details Scraper - Emails & Phones

Turn websites into B2B leads: emails (incl. hidden ones), validated phone numbers, LinkedIn, Facebook, Instagram and 7 more networks, company name and address. One clean row per company, generic vs personal email tags and MX check.

**Run it on Apify:** https://apify.com/karioski/contact-details-scraper

Pay per result, no subscription, failed items are not charged.

## Example input

```json
{
  "websites": [
    "apify.com",
    "https://www.crawlee.dev"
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
curl -X POST "https://api.apify.com/v2/acts/karioski~contact-details-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>"   -H "Content-Type: application/json"   -d @input.json
```
