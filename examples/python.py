import os

from crawlora_shopee import ShopeeClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with ShopeeClient(api_key=api_key) as client:
    categories = client.categories(region='sg')
    print('categories', categories)
    suggest = client.suggest(region='sg', keyword='headphones')
    print('suggest', suggest)
