# App Store & Google Play Reviews Scraper
# pip install apify-client
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")

run_input = {   'apps': [   'https://play.google.com/store/apps/details?id=com.spotify.music',
                'https://apps.apple.com/us/app/spotify-music-and-podcasts/id324684580'],
    'maxReviewsPerApp': 50,
    'countries': ['us']}

run = client.actor("karioski/app-reviews-scraper").call(run_input=run_input)
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
