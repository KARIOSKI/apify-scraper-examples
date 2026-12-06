// OLX Scraper - Poland, Portugal, Romania, Bulgaria & More
// npm install apify-client
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: '<YOUR_APIFY_TOKEN>' });

const input = {
    "searchQueries": [
        "iphone 13"
    ],
    "maxListingsPerSearch": 50,
    "proxyConfiguration": {
        "useApifyProxy": true
    }
};

const run = await client.actor('karioski/olx-scraper').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
