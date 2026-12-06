# Vinted Scraper - Second-Hand Prices, Brands & Sizes
# pip install apify-client
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")

run_input = {   'searchQueries': ['nike air force'],
    'maxItemsPerSearch': 50,
    'proxyConfiguration': {'useApifyProxy': True}}

run = client.actor("karioski/vinted-scraper").call(run_input=run_input)
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
