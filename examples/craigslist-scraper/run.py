# Craigslist Scraper - For Sale, Housing, Cars, Jobs & Gigs
# pip install apify-client
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")

run_input = {   'cities': ['sfbay'],
    'maxListingsPerSearch': 25,
    'proxyConfiguration': {'useApifyProxy': True}}

run = client.actor("karioski/craigslist-scraper").call(run_input=run_input)
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
