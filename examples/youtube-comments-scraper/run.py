# YouTube Comments Scraper - With Replies
# pip install apify-client
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")

run_input = {   'startUrls': ['https://www.youtube.com/watch?v=dQw4w9WgXcQ'],
    'maxComments': 50,
    'includeReplies': True,
    'proxyConfiguration': {'useApifyProxy': True, 'apifyProxyGroups': ['RESIDENTIAL']}}

run = client.actor("karioski/youtube-comments-scraper").call(run_input=run_input)
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
