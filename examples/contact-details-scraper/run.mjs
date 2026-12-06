// Contact Details Scraper - Emails & Phones
// npm install apify-client
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: '<YOUR_APIFY_TOKEN>' });

const input = {
    "websites": [
        "apify.com",
        "https://www.crawlee.dev"
    ]
};

const run = await client.actor('karioski/contact-details-scraper').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
