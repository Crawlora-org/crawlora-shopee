# Crawlora Shopee API client for PHP (`crawlora/shopee`)

This PHP package calls Crawlora's hosted Shopee API at `https://api.crawlora.net/api/v1`. It exposes 15 endpoints covering regional storefronts, categories, flash sales, shop discovery, and search hints. It does not call or scrape Shopee directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopee-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopee-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopee-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopee-php-pricing)

## Install

```sh
composer require crawlora/shopee
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopee-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopee-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Shopee\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("shopee-categories", ['region' => 'sg']);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 15 API operations.

## Supported Shopee API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-shopee/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopee-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopee-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-shopee). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-shopee/blob/main/docs/usage.md).
