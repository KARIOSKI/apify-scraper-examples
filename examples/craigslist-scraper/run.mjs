// Craigslist Scraper - For Sale, Housing, Cars, Jobs & Gigs
// npm install apify-client
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: '<YOUR_APIFY_TOKEN>' });

const input = {
    "cities": [
        "sfbay"
    ],
    "maxListingsPerSearch": 25,
    "proxyConfiguration": {
        "useApifyProxy": true
    }
};

const run = await client.actor('karioski/craigslist-scraper').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
