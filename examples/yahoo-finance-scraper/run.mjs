// Yahoo Finance Scraper - Stock Quotes, Statistics & History
// npm install apify-client
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: '<YOUR_APIFY_TOKEN>' });

const input = {
    "tickers": [
        "AAPL",
        "MSFT",
        "NVDA"
    ],
    "proxyConfiguration": {
        "useApifyProxy": true
    }
};

const run = await client.actor('karioski/yahoo-finance-scraper').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
