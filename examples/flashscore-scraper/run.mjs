// Flashscore Scraper - Live Scores, Results & Fixtures
// npm install apify-client
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: '<YOUR_APIFY_TOKEN>' });

const input = {
    "sports": [
        "football"
    ],
    "maxMatches": 200,
    "proxyConfiguration": {
        "useApifyProxy": false
    }
};

const run = await client.actor('karioski/flashscore-scraper').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
