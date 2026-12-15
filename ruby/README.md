# Crawlora Shopee API client for Ruby (`crawlora-shopee`)

This Ruby gem calls Crawlora's hosted Shopee API at `https://api.crawlora.net/api/v1`. It exposes 15 endpoints covering regional storefronts, categories, flash sales, shop discovery, and search hints; it does not call or scrape Shopee directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopee-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopee-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopee-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopee-ruby-pricing)

## Install

```ruby
gem "crawlora-shopee"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopee-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopee-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/shopee"

client = Crawlora::Shopee::Client.new
result = client.request("shopee-categories", JSON.parse("{\"region\": \"sg\"}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 15 API operations.

```ruby
client = Crawlora::Shopee::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Shopee API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-shopee/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopee-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopee-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-shopee) for account setup, the API operation reference, and release history.
