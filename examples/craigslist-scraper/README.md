# Craigslist Scraper - For Sale, Housing, Cars, Jobs & Gigs

Scrape Craigslist in any city: for sale, apartments, real estate, cars, jobs, gigs and services. Title, price, neighborhood and link, plus optional description, attributes, address, coordinates, post date and photos.

**Run it on Apify:** https://apify.com/karioski/craigslist-scraper

Pay per result, no subscription, failed items are not charged.

## Example input

```json
{
  "cities": [
    "sfbay"
  ],
  "maxListingsPerSearch": 25,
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
curl -X POST "https://api.apify.com/v2/acts/karioski~craigslist-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>"   -H "Content-Type: application/json"   -d @input.json
```
