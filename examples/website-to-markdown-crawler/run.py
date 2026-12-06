# Website to Markdown Crawler for LLM & RAG
# pip install apify-client
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")

run_input = {   'startUrls': [{'url': 'https://docs.apify.com/academy'}],
    'maxPages': 10,
    'chunkSize': 500}

run = client.actor("karioski/website-to-markdown-crawler").call(run_input=run_input)
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
