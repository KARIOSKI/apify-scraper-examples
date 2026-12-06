# Google Maps Scraper - Leads with Emails
# pip install apify-client
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")

run_input = {   'searchQueries': ['coffee'],
    'location': 'Paris, France',
    'maxPlacesPerSearch': 10,
    'enrichContacts': True}

run = client.actor("karioski/google-maps-scraper").call(run_input=run_input)
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
