# Google Hotels Scraper - Prices, Ratings, Deals & Booking Sites
# pip install apify-client
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")

run_input = {   'locations': ['Lisbon, Portugal'],
    'maxHotelsPerSearch': 20,
    'proxyConfiguration': {'useApifyProxy': False}}

run = client.actor("karioski/google-hotels-scraper").call(run_input=run_input)
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
