# Yahoo Finance Scraper - Stock Quotes, Statistics & History
# pip install apify-client
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")

run_input = {'tickers': ['AAPL', 'MSFT', 'NVDA'], 'proxyConfiguration': {'useApifyProxy': True}}

run = client.actor("karioski/yahoo-finance-scraper").call(run_input=run_input)
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
