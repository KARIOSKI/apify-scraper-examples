// Google Hotels Scraper - Prices, Ratings, Deals & Booking Sites
// npm install apify-client
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: '<YOUR_APIFY_TOKEN>' });

const input = {
    "locations": [
        "Lisbon, Portugal"
    ],
    "maxHotelsPerSearch": 20,
    "proxyConfiguration": {
        "useApifyProxy": false
    }
};

const run = await client.actor('karioski/google-hotels-scraper').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
