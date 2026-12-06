# Google Ads Transparency Scraper - Competitor Ads Spy

See every Google ad a competitor runs: Search, YouTube, Display, Maps, Play and Shopping ads from the Google Ads Transparency Center by advertiser name, domain or ID. Ad previews, format, last shown date, regions and variations.

**Run it on Apify:** https://apify.com/karioski/google-ads-transparency-scraper

Pay per result, no subscription, failed items are not charged.

## Example input

```json
{
  "advertisers": [
    "nike.com"
  ],
  "maxAdsPerAdvertiser": 20,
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
curl -X POST "https://api.apify.com/v2/acts/karioski~google-ads-transparency-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>"   -H "Content-Type: application/json"   -d @input.json
```
