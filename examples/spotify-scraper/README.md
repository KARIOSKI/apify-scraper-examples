# Spotify Scraper - Playlists, Albums, Artists & Tracks

Export Spotify playlists, albums, artist top tracks, tracks and podcast episodes: title, artists, duration, explicit flag, release date, cover art, 30s preview URL and track links. Paste links, get spreadsheets. No login or API key.

**Run it on Apify:** https://apify.com/karioski/spotify-scraper

Pay per result, no subscription, failed items are not charged.

## Example input

```json
{
  "urls": [
    "https://open.spotify.com/playlist/37i9dQZEVXbMDoHDwVN2tF",
    "https://open.spotify.com/album/1NAmidJlEaVgA3MpcPFYGq"
  ],
  "proxyConfiguration": {
    "useApifyProxy": true
  }
}
```

## Python

```bash
pip install apify-client
python run.py
```

## Node.js

```bash
npm install apify-client
node run.mjs
```

## cURL

```bash
curl -X POST "https://api.apify.com/v2/acts/karioski~spotify-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>"   -H "Content-Type: application/json"   -d @input.json
```
