// Amazon Best Sellers Scraper - Top 100, New Releases & Movers
// npm install apify-client
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: '<YOUR_APIFY_TOKEN>' });

const input = {
    "categories": [
        "electronics"
    ],
    "proxyConfiguration": {
        "useApifyProxy": true
    }
};

const run = await client.actor('karioski/amazon-bestsellers-scraper').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
