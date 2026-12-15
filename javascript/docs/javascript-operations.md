# Crawlora Shopee JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `15`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| shopee | `shopee.banners` | `shopee-banners` | `GET /shopee/banners` | `region` (query "my" \| "sg" \| "id" \| "th" \| "vn" \| "ph" \| "tw" \| "br" \| "mx" \| "co" \| "cl")<br>`slot` (query "HOME_CAROUSEL_01" \| "HOME_SKINNY_01" \| "HOME_NUZ_CAROUSEL_01" \| "HOME_FLOATING" \| "HOME_POPUP_01" \| "HOME_MALL_01")<br>`space_key` (query string) | `ApiKeyAuth` | `ShopeeBannersResponse` |  |
| shopee | `shopee.categories` | `shopee-categories` | `GET /shopee/categories` | `region` (query "my" \| "sg" \| "id" \| "th" \| "vn" \| "ph" \| "tw" \| "br" \| "mx" \| "co" \| "cl") | `ApiKeyAuth` | `ShopeeCategoriesResponse` |  |
| shopee | `shopee.categoryDetail` | `shopee-category-detail` | `GET /shopee/category-detail` | `region` (query "my" \| "sg" \| "id" \| "th" \| "vn" \| "ph" \| "tw" \| "br" \| "mx" \| "co" \| "cl")<br>`catids` (query string required) | `ApiKeyAuth` | `ShopeeCategoryDetailResponse` |  |
| shopee | `shopee.flashSale` | `shopee-flash-sale` | `GET /shopee/flash-sale` | `region` (query "my" \| "sg" \| "id" \| "th" \| "vn" \| "ph" \| "tw" \| "br" \| "mx" \| "co" \| "cl")<br>`limit` (query number)<br>`offset` (query number) | `ApiKeyAuth` | `ShopeeFlashSaleResponse` |  |
| shopee | `shopee.footer` | `shopee-footer` | `GET /shopee/footer` | `region` (query "my" \| "sg" \| "id" \| "th" \| "vn" \| "ph" \| "tw" \| "br" \| "mx" \| "co" \| "cl") | `ApiKeyAuth` | `ShopeeFooterResponse` |  |
| shopee | `shopee.home` | `shopee-home` | `GET /shopee/home` | `region` (query "my" \| "sg" \| "id" \| "th" \| "vn" \| "ph" \| "tw" \| "br" \| "mx" \| "co" \| "cl") | `ApiKeyAuth` | `ShopeeHomeResponse` |  |
| shopee | `shopee.homeCategories` | `shopee-home-categories` | `GET /shopee/home-categories` | `region` (query "my" \| "sg" \| "id" \| "th" \| "vn" \| "ph" \| "tw" \| "br" \| "mx" \| "co" \| "cl") | `ApiKeyAuth` | `ShopeeHomeCategoriesResponse` |  |
| shopee | `shopee.locationFilters` | `shopee-location-filters` | `GET /shopee/location-filters` | `region` (query "my" \| "sg" \| "id" \| "th" \| "vn" \| "ph" \| "tw" \| "br" \| "mx" \| "co" \| "cl") | `ApiKeyAuth` | `ShopeeLocationFiltersResponse` |  |
| shopee | `shopee.mallCategories` | `shopee-mall-categories` | `GET /shopee/mall-categories` | `region` (query "my" \| "sg" \| "id" \| "th" \| "vn" \| "ph" \| "tw" \| "br" \| "mx" \| "co" \| "cl") | `ApiKeyAuth` | `ShopeeMallCategoriesResponse` |  |
| shopee | `shopee.prefills` | `shopee-prefills` | `GET /shopee/prefills` | `region` (query "my" \| "sg" \| "id" \| "th" \| "vn" \| "ph" \| "tw" \| "br" \| "mx" \| "co" \| "cl") | `ApiKeyAuth` | `ShopeePrefillsResponse` |  |
| shopee | `shopee.searchFilters` | `shopee-search-filters` | `GET /shopee/search-filters` | `region` (query "my" \| "sg" \| "id" \| "th" \| "vn" \| "ph" \| "tw" \| "br" \| "mx" \| "co" \| "cl")<br>`keyword` (query string)<br>`category` (query string) | `ApiKeyAuth` | `ShopeeSearchFiltersResponse` |  |
| shopee | `shopee.searchHints` | `shopee-search-hints` | `GET /shopee/search-hints` | `region` (query "my" \| "sg" \| "id" \| "th" \| "vn" \| "ph" \| "tw" \| "br" \| "mx" \| "co" \| "cl")<br>`keyword` (query string required)<br>`version` (query number) | `ApiKeyAuth` | `ShopeeSearchHintsResponse` |  |
| shopee | `shopee.shopInfo` | `shopee-shop-info` | `GET /shopee/shop-info` | `region` (query "my" \| "sg" \| "id" \| "th" \| "vn" \| "ph" \| "tw" \| "br" \| "mx" \| "co" \| "cl")<br>`shop_id` (query number required) | `ApiKeyAuth` | `ShopeeShopInfoResponse` |  |
| shopee | `shopee.shops` | `shopee-shops` | `GET /shopee/shops` | `region` (query "my" \| "sg" \| "id" \| "th" \| "vn" \| "ph" \| "tw" \| "br" \| "mx" \| "co" \| "cl")<br>`limit` (query number)<br>`offset` (query number) | `ApiKeyAuth` | `ShopeeShopsResponse` |  |
| shopee | `shopee.suggest` | `shopee-suggest` | `GET /shopee/suggest` | `region` (query "my" \| "sg" \| "id" \| "th" \| "vn" \| "ph" \| "tw" \| "br" \| "mx" \| "co" \| "cl")<br>`keyword` (query string required) | `ApiKeyAuth` | `ShopeeSuggestResponse` |  |
