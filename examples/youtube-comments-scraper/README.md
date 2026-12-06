# YouTube Comments Scraper - With Replies

Extract YouTube comments and replies from videos, Shorts, channels, playlists or search. Likes, reply counts, pinned and hearted flags, creator replies, keyword filter and video context on every row. For sentiment analysis, research and AI datasets.

**Run it on Apify:** https://apify.com/karioski/youtube-comments-scraper

Pay per result, no subscription, failed items are not charged.

## Example input

```json
{
  "startUrls": [
    "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
  ],
  "maxComments": 50,
  "includeReplies": true,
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
curl -X POST "https://api.apify.com/v2/acts/karioski~youtube-comments-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>"   -H "Content-Type: application/json"   -d @input.json
```
