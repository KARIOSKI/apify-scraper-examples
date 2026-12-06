// Website to Markdown Crawler for LLM & RAG
// npm install apify-client
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: '<YOUR_APIFY_TOKEN>' });

const input = {
    "startUrls": [
        {
            "url": "https://docs.apify.com/academy"
        }
    ],
    "maxPages": 10,
    "chunkSize": 500
};

const run = await client.actor('karioski/website-to-markdown-crawler').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
