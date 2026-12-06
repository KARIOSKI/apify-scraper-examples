// RAG Web Browser - Web Search for AI Agents
// npm install apify-client
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: '<YOUR_APIFY_TOKEN>' });

const input = {
    "query": "best vector database for RAG"
};

const run = await client.actor('karioski/rag-web-search-browser').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
