# Google Maps Scraper - Leads with Emails

Extract Google Maps places with phone, website, address, rating and review count, then get each business's emails and social profiles from its website in the same run. Build B2B lead lists for any niche and city. Pay per place.

**Run it on Apify:** https://apify.com/karioski/google-maps-scraper

Pay per result, no subscription, failed items are not charged.

## Example input

```json
{
  "searchQueries": [
    "coffee"
  ],
  "location": "Paris, France",
  "maxPlacesPerSearch": 10,
  "enrichContacts": true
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
curl -X POST "https://api.apify.com/v2/acts/karioski~google-maps-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>"   -H "Content-Type: application/json"   -d @input.json
```
