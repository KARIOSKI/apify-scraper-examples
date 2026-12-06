# RAG Web Browser - Web Search for AI Agents
# pip install apify-client
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")

run_input = {'query': 'best vector database for RAG'}

run = client.actor("karioski/rag-web-search-browser").call(run_input=run_input)
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
