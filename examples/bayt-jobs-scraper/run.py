# Bayt Jobs Scraper - Gulf & Middle East Jobs
# pip install apify-client
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")

run_input = {   'keywords': ['accountant'],
    'countries': ['uae', 'saudi-arabia'],
    'maxJobsPerSearch': 20,
    'proxyConfiguration': {'useApifyProxy': True}}

run = client.actor("karioski/bayt-jobs-scraper").call(run_input=run_input)
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
