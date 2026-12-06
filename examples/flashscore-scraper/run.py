# Flashscore Scraper - Live Scores, Results & Fixtures
# pip install apify-client
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")

run_input = {   'sports': ['football'],
    'maxMatches': 200,
    'proxyConfiguration': {'useApifyProxy': False}}

run = client.actor("karioski/flashscore-scraper").call(run_input=run_input)
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
