# App Store & Google Play Reviews Scraper

Reviews and app data from Google Play and the Apple App Store in one run: ratings, installs, histogram, versions, developer email, plus reviews by country with star filter and developer replies. Find competitor apps by keyword.

**Run it on Apify:** https://apify.com/karioski/app-reviews-scraper

Pay per result, no subscription, failed items are not charged.

## Example input

```json
{
  "apps": [
    "https://play.google.com/store/apps/details?id=com.spotify.music",
    "https://apps.apple.com/us/app/spotify-music-and-podcasts/id324684580"
  ],
  "maxReviewsPerApp": 50,
  "countries": [
    "us"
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
curl -X POST "https://api.apify.com/v2/acts/karioski~app-reviews-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>"   -H "Content-Type: application/json"   -d @input.json
```
