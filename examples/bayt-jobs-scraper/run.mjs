// Bayt Jobs Scraper - Gulf & Middle East Jobs
// npm install apify-client
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: '<YOUR_APIFY_TOKEN>' });

const input = {
    "keywords": [
        "accountant"
    ],
    "countries": [
        "uae",
        "saudi-arabia"
    ],
    "maxJobsPerSearch": 20,
    "proxyConfiguration": {
        "useApifyProxy": true
    }
};

const run = await client.actor('karioski/bayt-jobs-scraper').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
