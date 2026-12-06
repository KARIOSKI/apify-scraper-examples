# Amazon Scraper - Prices, BSR & Sales Volume
# pip install apify-client
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")

run_input = {   'searchQueries': ['wireless earbuds'],
    'maxItemsPerSearch': 10,
    'proxyConfiguration': {   'useApifyProxy': True,
                              'apifyProxyGroups': ['RESIDENTIAL'],
                              'apifyProxyCountry': 'US'}}

run = client.actor("karioski/amazon-scraper").call(run_input=run_input)
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
