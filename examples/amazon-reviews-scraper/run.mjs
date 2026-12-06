// Amazon Review Insights - Ratings, Customers Say & Aspects
// npm install apify-client
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: '<YOUR_APIFY_TOKEN>' });

const input = {
    "products": [
        "B0D1XD1ZV3",
        "B07FZ8S74R"
    ],
    "proxyConfiguration": {
        "useApifyProxy": true
    }
};

const run = await client.actor('karioski/amazon-reviews-scraper').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
