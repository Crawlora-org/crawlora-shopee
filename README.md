# Shopee clients for Crawlora

Official Crawlora client packages for the hosted Shopee API. Access 15 API endpoints covering regional storefronts, categories, flash sales, shop discovery, and search hints from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Shopee locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Shopee or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopee-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopee-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopee-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopee-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/shopee`](javascript/README.md)
- Python: [`crawlora-shopee`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-shopee`](go.mod)
- Ruby: [`crawlora-shopee`](ruby/README.md)
- Java: [`net.crawlora:crawlora-shopee:0.1.0`](java/README.md)
- PHP: [`crawlora/shopee`](php/README.md)
- Rust: [`crawlora-shopee`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopee-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopee-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopee-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 15 selected public Shopee API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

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

## License

MIT. See [LICENSE](LICENSE).
