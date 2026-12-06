# YouTube Transcript Scraper - Subtitles & SRT

Get YouTube transcripts, subtitles and captions in bulk from videos, Shorts, playlists and whole channels. Pick the language, get plain text, timed segments, SRT or VTT. Ready for AI summaries, RAG and content repurposing. No login, no API key.

**Run it on Apify:** https://apify.com/karioski/youtube-transcript-scraper

Pay per result, no subscription, failed items are not charged.

## Example input

```json
{
  "startUrls": [
    "https://www.youtube.com/watch?v=jNQXAC9IVRw"
  ],
  "maxVideosPerSource": 5,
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
curl -X POST "https://api.apify.com/v2/acts/karioski~youtube-transcript-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>"   -H "Content-Type: application/json"   -d @input.json
```
