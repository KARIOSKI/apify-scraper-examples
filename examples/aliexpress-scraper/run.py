# AliExpress Scraper - Products, Prices, Orders & Ratings
# pip install apify-client
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")

run_input = {   'searchQueries': ['wireless earbuds'],
    'maxProductsPerSearch': 60,
    'proxyConfiguration': {'useApifyProxy': False}}

run = client.actor("karioski/aliexpress-scraper").call(run_input=run_input)
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
