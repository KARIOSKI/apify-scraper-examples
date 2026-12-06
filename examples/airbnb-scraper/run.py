# Airbnb Scraper - Listings, Prices, Ratings, Hosts & Amenities
# pip install apify-client
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")

run_input = {   'locations': ['Barcelona, Spain'],
    'maxListingsPerSearch': 20,
    'proxyConfiguration': {'useApifyProxy': True}}

run = client.actor("karioski/airbnb-scraper").call(run_input=run_input)
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
