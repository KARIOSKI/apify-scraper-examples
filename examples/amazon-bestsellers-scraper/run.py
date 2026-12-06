# Amazon Best Sellers Scraper - Top 100, New Releases & Movers
# pip install apify-client
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")

run_input = {'categories': ['electronics'], 'proxyConfiguration': {'useApifyProxy': True}}

run = client.actor("karioski/amazon-bestsellers-scraper").call(run_input=run_input)
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
