# @crawlora-org/shopee — Shopee API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted Shopee API.
It exposes 15 API endpoints for regional storefronts, categories, flash sales, shop discovery, and search hints through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopee-javascript-homepage). It does not run a browser or scrape Shopee locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by Shopee or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopee-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopee-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopee-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopee-javascript-pricing)

## Install

```sh
npm install @crawlora-org/shopee
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopee-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopee-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { ShopeeClient } from "@crawlora-org/shopee";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new ShopeeClient({ apiKey });
const result1 = await client.categories({ region: "sg" });
console.log(result1);
const result2 = await client.suggest({ region: "sg", keyword: "headphones" });
console.log(result2);
```

The client also exports `Client` as an alias for `ShopeeClient`. Operation
methods are available directly in camelCase and through the `shopee`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-shopee/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-shopee/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported Shopee API endpoints

This package exposes each route below as a direct method and through the `shopee` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-shopee/blob/main/docs/usage.md) for complete input details.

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

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
