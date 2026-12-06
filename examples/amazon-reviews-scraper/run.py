# Amazon Review Insights - Ratings, Customers Say & Aspects
# pip install apify-client
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")

run_input = {   'products': ['B0D1XD1ZV3', 'B07FZ8S74R'],
    'proxyConfiguration': {'useApifyProxy': True}}

run = client.actor("karioski/amazon-reviews-scraper").call(run_input=run_input)
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
