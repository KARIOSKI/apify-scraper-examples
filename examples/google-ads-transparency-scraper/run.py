# Google Ads Transparency Scraper - Competitor Ads Spy
# pip install apify-client
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")

run_input = {   'advertisers': ['nike.com'],
    'maxAdsPerAdvertiser': 20,
    'proxyConfiguration': {'useApifyProxy': False}}

run = client.actor("karioski/google-ads-transparency-scraper").call(run_input=run_input)
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
