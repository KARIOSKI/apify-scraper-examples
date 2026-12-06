// Reed Jobs Scraper - UK Jobs, Salaries & Companies
// npm install apify-client
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: '<YOUR_APIFY_TOKEN>' });

const input = {
    "keywords": [
        "data engineer"
    ],
    "location": "London",
    "maxJobsPerSearch": 25,
    "proxyConfiguration": {
        "useApifyProxy": true
    }
};

const run = await client.actor('karioski/reed-jobs-scraper').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
