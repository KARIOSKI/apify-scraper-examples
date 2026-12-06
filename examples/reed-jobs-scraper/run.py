# Reed Jobs Scraper - UK Jobs, Salaries & Companies
# pip install apify-client
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")

run_input = {   'keywords': ['data engineer'],
    'location': 'London',
    'maxJobsPerSearch': 25,
    'proxyConfiguration': {'useApifyProxy': True}}

run = client.actor("karioski/reed-jobs-scraper").call(run_input=run_input)
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
