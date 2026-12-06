# Contact Details Scraper - Emails & Phones
# pip install apify-client
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")

run_input = {'websites': ['apify.com', 'https://www.crawlee.dev']}

run = client.actor("karioski/contact-details-scraper").call(run_input=run_input)
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
