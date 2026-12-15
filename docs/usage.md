# Shopee API endpoint reference and client usage

This reference lists all 15 public Shopee API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/shopee`, `crawlora-shopee`, and `crawlora-shopee` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Shopee locally; Crawlora is independent from and not endorsed by Shopee or its owners.

The package tracks the public API contract revision `sha256:53dcff2904046d0cd6dfe97b75ecac57e9d8ba27ef4aa011a282ef2db9c47cc9` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `shopee`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `banners` | `banners` | `shopee.banners` | `GET /shopee/banners` | `region` (query, optional; values: `my`, `sg`, `id`, `th`, `vn`, `ph`, `tw`, `br`, `mx`, `co`, `cl`), `slot` (query, optional; values: `HOME_CAROUSEL_01`, `HOME_SKINNY_01`, `HOME_NUZ_CAROUSEL_01`, `HOME_FLOATING`, `HOME_POPUP_01`, `HOME_MALL_01`), `space_key` (query, optional) | Get Shopee homepage banners |
| `categories` | `categories` | `shopee.categories` | `GET /shopee/categories` | `region` (query, optional; values: `my`, `sg`, `id`, `th`, `vn`, `ph`, `tw`, `br`, `mx`, `co`, `cl`) | Get the Shopee category tree |
| `categoryDetail` | `category_detail` | `shopee.category_detail` | `GET /shopee/category-detail` | `region` (query, optional; values: `my`, `sg`, `id`, `th`, `vn`, `ph`, `tw`, `br`, `mx`, `co`, `cl`), `catids` (query, required) | Get localized Shopee category details |
| `flashSale` | `flash_sale` | `shopee.flash_sale` | `GET /shopee/flash-sale` | `region` (query, optional; values: `my`, `sg`, `id`, `th`, `vn`, `ph`, `tw`, `br`, `mx`, `co`, `cl`), `limit` (query, optional), `offset` (query, optional) | Get the Shopee flash-sale window |
| `footer` | `footer` | `shopee.footer` | `GET /shopee/footer` | `region` (query, optional; values: `my`, `sg`, `id`, `th`, `vn`, `ph`, `tw`, `br`, `mx`, `co`, `cl`) | Get the Shopee footer layout |
| `home` | `home` | `shopee.home` | `GET /shopee/home` | `region` (query, optional; values: `my`, `sg`, `id`, `th`, `vn`, `ph`, `tw`, `br`, `mx`, `co`, `cl`) | Get the Shopee homepage feed |
| `homeCategories` | `home_categories` | `shopee.home_categories` | `GET /shopee/home-categories` | `region` (query, optional; values: `my`, `sg`, `id`, `th`, `vn`, `ph`, `tw`, `br`, `mx`, `co`, `cl`) | Get Shopee homepage category tiles |
| `locationFilters` | `location_filters` | `shopee.location_filters` | `GET /shopee/location-filters` | `region` (query, optional; values: `my`, `sg`, `id`, `th`, `vn`, `ph`, `tw`, `br`, `mx`, `co`, `cl`) | Get Shopee location filter vocabulary |
| `mallCategories` | `mall_categories` | `shopee.mall_categories` | `GET /shopee/mall-categories` | `region` (query, optional; values: `my`, `sg`, `id`, `th`, `vn`, `ph`, `tw`, `br`, `mx`, `co`, `cl`) | Get Shopee's official-shop category directory |
| `prefills` | `prefills` | `shopee.prefills` | `GET /shopee/prefills` | `region` (query, optional; values: `my`, `sg`, `id`, `th`, `vn`, `ph`, `tw`, `br`, `mx`, `co`, `cl`) | Get Shopee search landing prefills |
| `searchFilters` | `search_filters` | `shopee.search_filters` | `GET /shopee/search-filters` | `region` (query, optional; values: `my`, `sg`, `id`, `th`, `vn`, `ph`, `tw`, `br`, `mx`, `co`, `cl`), `keyword` (query, optional), `category` (query, optional) | Get Shopee search filter vocabulary |
| `searchHints` | `search_hints` | `shopee.search_hints` | `GET /shopee/search-hints` | `region` (query, optional; values: `my`, `sg`, `id`, `th`, `vn`, `ph`, `tw`, `br`, `mx`, `co`, `cl`), `keyword` (query, required), `version` (query, optional) | Get Shopee keyword hints |
| `shopInfo` | `shop_info` | `shopee.shop_info` | `GET /shopee/shop-info` | `region` (query, optional; values: `my`, `sg`, `id`, `th`, `vn`, `ph`, `tw`, `br`, `mx`, `co`, `cl`), `shop_id` (query, required) | Resolve a Shopee shop identity |
| `shops` | `shops` | `shopee.shops` | `GET /shopee/shops` | `region` (query, optional; values: `my`, `sg`, `id`, `th`, `vn`, `ph`, `tw`, `br`, `mx`, `co`, `cl`), `limit` (query, optional), `offset` (query, optional) | List Shopee official shops |
| `suggest` | `suggest` | `shopee.suggest` | `GET /shopee/suggest` | `region` (query, optional; values: `my`, `sg`, `id`, `th`, `vn`, `ph`, `tw`, `br`, `mx`, `co`, `cl`), `keyword` (query, required) | Get Shopee search suggestions |

## Client forms

- JavaScript: import `ShopeeClient` (also exported as `Client`) from `@crawlora-org/shopee`; use `new ShopeeClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `ShopeeClient` (also exported as `Client`) from `crawlora_shopee`; use `with ShopeeClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncShopeeClient`, used with `async with` and `await`.
- Rust: add `crawlora-shopee` with Cargo; import `Client` and the generated operation parameter struct, then call `client.shopee.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-shopee/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
