// Google Maps Scraper - Leads with Emails
// npm install apify-client
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: '<YOUR_APIFY_TOKEN>' });

const input = {
    "searchQueries": [
        "coffee"
    ],
    "location": "Paris, France",
    "maxPlacesPerSearch": 10,
    "enrichContacts": true
};

const run = await client.actor('karioski/google-maps-scraper').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
