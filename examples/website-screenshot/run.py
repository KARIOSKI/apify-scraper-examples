# Website Screenshot - Full Page, Mobile & PDF
# pip install apify-client
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")

run_input = {'urls': ['https://apify.com', 'stripe.com'], 'devices': ['desktop', 'mobile']}

run = client.actor("karioski/website-screenshot").call(run_input=run_input)
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
