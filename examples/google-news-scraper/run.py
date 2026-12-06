# Google News Scraper - Articles, Sources & Full Text
# pip install apify-client
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")

run_input = {'queries': ['electric vehicles']}

run = client.actor("karioski/google-news-scraper").call(run_input=run_input)
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
