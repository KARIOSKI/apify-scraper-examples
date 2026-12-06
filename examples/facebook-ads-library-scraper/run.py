# Facebook Ads Library Scraper - Meta Ads Spy
# pip install apify-client
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")

run_input = {   'searchQueries': ['nike'],
    'maxAdsPerSearch': 30,
    'proxyConfiguration': {'useApifyProxy': False}}

run = client.actor("karioski/facebook-ads-library-scraper").call(run_input=run_input)
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
