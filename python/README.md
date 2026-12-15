# crawlora-shopee — Shopee API client for Python

Python client for Crawlora's hosted Shopee API. It exposes 15 API endpoints covering regional storefronts, categories, flash sales, shop discovery, and search hints. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopee-python-homepage); the package does not run a browser or scrape
Shopee locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Shopee or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopee-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopee-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopee-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopee-python-pricing)

## Install

```sh
python -m pip install crawlora-shopee
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopee-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopee-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_shopee import ShopeeClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with ShopeeClient(api_key=api_key) as client:
    result_1 = client.categories(region='sg')
    print(result_1)
    result_2 = client.suggest(region='sg', keyword='headphones')
    print(result_2)
```

The package also exports `Client` as an alias for `ShopeeClient`. Operation
methods are available directly in snake_case and through the `shopee`
group. The async package client is `AsyncShopeeClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-shopee/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-shopee/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_shopee import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.categories(region='sg')
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-shopee/blob/main/examples/python.py) for a complete usage example.

## Supported Shopee API endpoints

This package exposes every route below through direct snake_case methods and the `shopee` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-shopee/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/shopee/banners` | `shopee-banners` | Get Shopee homepage banners |
| `GET` | `/shopee/categories` | `shopee-categories` | Get the Shopee category tree |
| `GET` | `/shopee/category-detail` | `shopee-category-detail` | Get localized Shopee category details |
| `GET` | `/shopee/flash-sale` | `shopee-flash-sale` | Get the Shopee flash-sale window |
| `GET` | `/shopee/footer` | `shopee-footer` | Get the Shopee footer layout |
| `GET` | `/shopee/home` | `shopee-home` | Get the Shopee homepage feed |
| `GET` | `/shopee/home-categories` | `shopee-home-categories` | Get Shopee homepage category tiles |
| `GET` | `/shopee/location-filters` | `shopee-location-filters` | Get Shopee location filter vocabulary |
| `GET` | `/shopee/mall-categories` | `shopee-mall-categories` | Get Shopee's official-shop category directory |
| `GET` | `/shopee/prefills` | `shopee-prefills` | Get Shopee search landing prefills |
| `GET` | `/shopee/search-filters` | `shopee-search-filters` | Get Shopee search filter vocabulary |
| `GET` | `/shopee/search-hints` | `shopee-search-hints` | Get Shopee keyword hints |
| `GET` | `/shopee/shop-info` | `shopee-shop-info` | Resolve a Shopee shop identity |
| `GET` | `/shopee/shops` | `shopee-shops` | List Shopee official shops |
| `GET` | `/shopee/suggest` | `shopee-suggest` | Get Shopee search suggestions |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
