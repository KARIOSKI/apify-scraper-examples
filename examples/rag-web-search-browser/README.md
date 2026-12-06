# RAG Web Browser - Web Search for AI Agents

Give AI agents the web: search Google or DuckDuckGo and get the top pages as clean, LLM-ready Markdown in seconds, or read any URL. Token limits, JS rendering only when needed and a Standby API for low latency. Works with MCP clients.

**Run it on Apify:** https://apify.com/karioski/rag-web-search-browser

Pay per result, no subscription, failed items are not charged.

## Example input

```json
{
  "query": "best vector database for RAG"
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
curl -X POST "https://api.apify.com/v2/acts/karioski~rag-web-search-browser/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>"   -H "Content-Type: application/json"   -d @input.json
```
