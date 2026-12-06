# Spotify Scraper - Playlists, Albums, Artists & Tracks
# pip install apify-client
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")

run_input = {   'urls': [   'https://open.spotify.com/playlist/37i9dQZEVXbMDoHDwVN2tF',
                'https://open.spotify.com/album/1NAmidJlEaVgA3MpcPFYGq'],
    'proxyConfiguration': {'useApifyProxy': True}}

run = client.actor("karioski/spotify-scraper").call(run_input=run_input)
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
