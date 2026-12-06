# Google Flights Scraper - Flight Prices, Airlines, Stops & CO2
# pip install apify-client
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")

run_input = {   'origins': ['JFK'],
    'destinations': ['LHR'],
    'departureDates': ['+30'],
    'maxFlightsPerSearch': 15,
    'proxyConfiguration': {'useApifyProxy': False}}

run = client.actor("karioski/google-flights-scraper").call(run_input=run_input)
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
