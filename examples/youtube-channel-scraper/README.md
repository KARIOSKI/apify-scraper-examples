# YouTube Channel Scraper - Emails, Subscribers & Stats

Scrape YouTube channels by URL, @handle or keyword search: subscribers, total views, video count, country, joined date, links, social profiles and public business emails from the description and the channel's website. For influencer marketing and outreach.

**Run it on Apify:** https://apify.com/karioski/youtube-channel-scraper

Pay per result, no subscription, failed items are not charged.

## Example input

```json
{
  "startUrls": [
    "https://www.youtube.com/@mkbhd",
    "@veritasium"
  ],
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
curl -X POST "https://api.apify.com/v2/acts/karioski~youtube-channel-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>"   -H "Content-Type: application/json"   -d @input.json
```
