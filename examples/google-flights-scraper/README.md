# Google Flights Scraper - Flight Prices, Airlines, Stops & CO2

Scrape Google Flights for any route and dates: total price, airlines, stops, layovers, departure and arrival times, duration, CO2 emissions and price level (low/typical/high). One-way or round trip, all cabins, multiple routes and dates in one run.

**Run it on Apify:** https://apify.com/karioski/google-flights-scraper

Pay per result, no subscription, failed items are not charged.

## Example input

```json
{
  "origins": [
    "JFK"
  ],
  "destinations": [
    "LHR"
  ],
  "departureDates": [
    "+30"
  ],
  "maxFlightsPerSearch": 15,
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
curl -X POST "https://api.apify.com/v2/acts/karioski~google-flights-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>"   -H "Content-Type: application/json"   -d @input.json
```
