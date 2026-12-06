// Spotify Scraper - Playlists, Albums, Artists & Tracks
// npm install apify-client
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: '<YOUR_APIFY_TOKEN>' });

const input = {
    "urls": [
        "https://open.spotify.com/playlist/37i9dQZEVXbMDoHDwVN2tF",
        "https://open.spotify.com/album/1NAmidJlEaVgA3MpcPFYGq"
    ],
    "proxyConfiguration": {
        "useApifyProxy": true
    }
};

const run = await client.actor('karioski/spotify-scraper').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
