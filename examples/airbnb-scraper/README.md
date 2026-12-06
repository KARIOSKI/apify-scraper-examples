# Airbnb Scraper - Listings, Prices, Ratings, Hosts & Amenities

Scrape Airbnb search results by city with dates, guests and price filters: real stay prices, per-night price, rating, reviews, coordinates and photos. Optional full details: amenities, house rules, rating categories, superhost, host profile.

**Run it on Apify:** https://apify.com/karioski/airbnb-scraper

Pay per result, no subscription, failed items are not charged.

## Example input

```json
{
  "locations": [
    "Barcelona, Spain"
  ],
  "maxListingsPerSearch": 20,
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
curl -X POST "https://api.apify.com/v2/acts/karioski~airbnb-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>"   -H "Content-Type: application/json"   -d @input.json
```
