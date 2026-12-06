// Website Screenshot - Full Page, Mobile & PDF
// npm install apify-client
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: '<YOUR_APIFY_TOKEN>' });

const input = {
    "urls": [
        "https://apify.com",
        "stripe.com"
    ],
    "devices": [
        "desktop",
        "mobile"
    ]
};

const run = await client.actor('karioski/website-screenshot').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
