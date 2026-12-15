import os

from crawlora_fanaticscollect import FanaticsCollectClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with FanaticsCollectClient(api_key=api_key) as client:
    auctions = client.auctions()
    print('auctions', auctions)
    sold_items = client.sold_items(title='aaron judge')
    print('sold_items', sold_items)
