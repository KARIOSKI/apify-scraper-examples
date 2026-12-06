// Airbnb Scraper - Listings, Prices, Ratings, Hosts & Amenities
// npm install apify-client
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: '<YOUR_APIFY_TOKEN>' });

const input = {
    "locations": [
        "Barcelona, Spain"
    ],
    "maxListingsPerSearch": 20,
    "proxyConfiguration": {
        "useApifyProxy": true
    }
};

const run = await client.actor('karioski/airbnb-scraper').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
