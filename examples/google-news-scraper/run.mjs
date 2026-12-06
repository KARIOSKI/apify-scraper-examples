// Google News Scraper - Articles, Sources & Full Text
// npm install apify-client
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: '<YOUR_APIFY_TOKEN>' });

const input = {
    "queries": [
        "electric vehicles"
    ]
};

const run = await client.actor('karioski/google-news-scraper').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
