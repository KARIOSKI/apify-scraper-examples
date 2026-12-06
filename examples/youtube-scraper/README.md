# YouTube Scraper - Videos, Channels & Search

Scrape YouTube search results, channels and playlists with filters (upload date, sort, duration). Exact views, likes, subscribers, tags, description and publish date for every video, as numbers ready for analysis. Fast, no login, pay per video.

**Run it on Apify:** https://apify.com/karioski/youtube-scraper

Pay per result, no subscription, failed items are not charged.

## Example input

```json
{
  "searchQueries": [
    "rust programming tutorial"
  ],
  "maxResults": 10,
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
curl -X POST "https://api.apify.com/v2/acts/karioski~youtube-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>"   -H "Content-Type: application/json"   -d @input.json
```
