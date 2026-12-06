// AliExpress Scraper - Products, Prices, Orders & Ratings
// npm install apify-client
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: '<YOUR_APIFY_TOKEN>' });

const input = {
    "searchQueries": [
        "wireless earbuds"
    ],
    "maxProductsPerSearch": 60,
    "proxyConfiguration": {
        "useApifyProxy": false
    }
};

const run = await client.actor('karioski/aliexpress-scraper').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
