# Website Screenshot - Full Page, Mobile & PDF

Take full-page screenshots of any website in bulk: desktop, laptop, tablet and mobile in one run, PNG, JPEG or PDF, lazy images loaded, cookie banners hidden, dark mode and element screenshots. Direct image links for every capture. Pay per screenshot.

**Run it on Apify:** https://apify.com/karioski/website-screenshot

Pay per result, no subscription, failed items are not charged.

## Example input

```json
{
  "urls": [
    "https://apify.com",
    "stripe.com"
  ],
  "devices": [
    "desktop",
    "mobile"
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
curl -X POST "https://api.apify.com/v2/acts/karioski~website-screenshot/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>"   -H "Content-Type: application/json"   -d @input.json
```
