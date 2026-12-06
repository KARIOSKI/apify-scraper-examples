# YouTube Transcript Scraper - Subtitles & SRT
# pip install apify-client
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")

run_input = {   'startUrls': ['https://www.youtube.com/watch?v=jNQXAC9IVRw'],
    'maxVideosPerSource': 5,
    'proxyConfiguration': {'useApifyProxy': True, 'apifyProxyGroups': ['RESIDENTIAL']}}

run = client.actor("karioski/youtube-transcript-scraper").call(run_input=run_input)
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
