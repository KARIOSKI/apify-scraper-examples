// Google Flights Scraper - Flight Prices, Airlines, Stops & CO2
// npm install apify-client
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: '<YOUR_APIFY_TOKEN>' });

const input = {
    "origins": [
        "JFK"
    ],
    "destinations": [
        "LHR"
    ],
    "departureDates": [
        "+30"
    ],
    "maxFlightsPerSearch": 15,
    "proxyConfiguration": {
        "useApifyProxy": false
    }
};

const run = await client.actor('karioski/google-flights-scraper').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
