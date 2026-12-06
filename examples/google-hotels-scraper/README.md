# Google Hotels Scraper - Prices, Ratings, Deals & Booking Sites

Scrape Google Hotels for any city and dates: nightly price, deal labels, rating, reviews, star distribution, hotel class and amenities. Optional details: address, phone, website, prices from every booking site, location score and price level.

**Run it on Apify:** https://apify.com/karioski/google-hotels-scraper

Pay per result, no subscription, failed items are not charged.

## Example input

```json
{
  "locations": [
    "Lisbon, Portugal"
  ],
  "maxHotelsPerSearch": 20,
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
curl -X POST "https://api.apify.com/v2/acts/karioski~google-hotels-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>"   -H "Content-Type: application/json"   -d @input.json
```
