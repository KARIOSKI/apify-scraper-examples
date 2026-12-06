# Website to Markdown Crawler for LLM & RAG

Crawl any website into clean, LLM-ready Markdown: main content only, tables and code kept, RAG chunks with heading paths and token counts, sitemap discovery and JavaScript rendering only when needed. Also outputs SITE.md and llms.txt.

**Run it on Apify:** https://apify.com/karioski/website-to-markdown-crawler

Pay per result, no subscription, failed items are not charged.

## Example input

```json
{
  "startUrls": [
    {
      "url": "https://docs.apify.com/academy"
    }
  ],
  "maxPages": 10,
  "chunkSize": 500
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
curl -X POST "https://api.apify.com/v2/acts/karioski~website-to-markdown-crawler/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>"   -H "Content-Type: application/json"   -d @input.json
```
