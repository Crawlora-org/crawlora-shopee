# Crawlora Shopee Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `15`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| shopee | `shopee.banners` | `shopee-banners` | `GET /shopee/banners` | `region` (query String enum{my, sg, id, th, vn, ph, tw, br, mx, co, cl})<br>`slot` (query String enum{HOME_CAROUSEL_01, HOME_SKINNY_01, HOME_NUZ_CAROUSEL_01, HOME_FLOATING, HOME_POPUP_01, HOME_MALL_01})<br>`space_key` (query String) | `ApiKeyAuth` | `ShopeeBannersResponse` |  |
| shopee | `shopee.categories` | `shopee-categories` | `GET /shopee/categories` | `region` (query String enum{my, sg, id, th, vn, ph, tw, br, mx, co, cl}) | `ApiKeyAuth` | `ShopeeCategoriesResponse` |  |
| shopee | `shopee.category_detail` | `shopee-category-detail` | `GET /shopee/category-detail` | `region` (query String enum{my, sg, id, th, vn, ph, tw, br, mx, co, cl})<br>`catids` (query String required) | `ApiKeyAuth` | `ShopeeCategoryDetailResponse` |  |
| shopee | `shopee.flash_sale` | `shopee-flash-sale` | `GET /shopee/flash-sale` | `region` (query String enum{my, sg, id, th, vn, ph, tw, br, mx, co, cl})<br>`limit` (query i64)<br>`offset` (query i64) | `ApiKeyAuth` | `ShopeeFlashSaleResponse` |  |
| shopee | `shopee.footer` | `shopee-footer` | `GET /shopee/footer` | `region` (query String enum{my, sg, id, th, vn, ph, tw, br, mx, co, cl}) | `ApiKeyAuth` | `ShopeeFooterResponse` |  |
| shopee | `shopee.home` | `shopee-home` | `GET /shopee/home` | `region` (query String enum{my, sg, id, th, vn, ph, tw, br, mx, co, cl}) | `ApiKeyAuth` | `ShopeeHomeResponse` |  |
| shopee | `shopee.home_categories` | `shopee-home-categories` | `GET /shopee/home-categories` | `region` (query String enum{my, sg, id, th, vn, ph, tw, br, mx, co, cl}) | `ApiKeyAuth` | `ShopeeHomeCategoriesResponse` |  |
| shopee | `shopee.location_filters` | `shopee-location-filters` | `GET /shopee/location-filters` | `region` (query String enum{my, sg, id, th, vn, ph, tw, br, mx, co, cl}) | `ApiKeyAuth` | `ShopeeLocationFiltersResponse` |  |
| shopee | `shopee.mall_categories` | `shopee-mall-categories` | `GET /shopee/mall-categories` | `region` (query String enum{my, sg, id, th, vn, ph, tw, br, mx, co, cl}) | `ApiKeyAuth` | `ShopeeMallCategoriesResponse` |  |
| shopee | `shopee.prefills` | `shopee-prefills` | `GET /shopee/prefills` | `region` (query String enum{my, sg, id, th, vn, ph, tw, br, mx, co, cl}) | `ApiKeyAuth` | `ShopeePrefillsResponse` |  |
| shopee | `shopee.search_filters` | `shopee-search-filters` | `GET /shopee/search-filters` | `region` (query String enum{my, sg, id, th, vn, ph, tw, br, mx, co, cl})<br>`keyword` (query String)<br>`category` (query String) | `ApiKeyAuth` | `ShopeeSearchFiltersResponse` |  |
| shopee | `shopee.search_hints` | `shopee-search-hints` | `GET /shopee/search-hints` | `region` (query String enum{my, sg, id, th, vn, ph, tw, br, mx, co, cl})<br>`keyword` (query String required)<br>`version` (query i64) | `ApiKeyAuth` | `ShopeeSearchHintsResponse` |  |
| shopee | `shopee.shop_info` | `shopee-shop-info` | `GET /shopee/shop-info` | `region` (query String enum{my, sg, id, th, vn, ph, tw, br, mx, co, cl})<br>`shop_id` (query i64 required) | `ApiKeyAuth` | `ShopeeShopInfoResponse` |  |
| shopee | `shopee.shops` | `shopee-shops` | `GET /shopee/shops` | `region` (query String enum{my, sg, id, th, vn, ph, tw, br, mx, co, cl})<br>`limit` (query i64)<br>`offset` (query i64) | `ApiKeyAuth` | `ShopeeShopsResponse` |  |
| shopee | `shopee.suggest` | `shopee-suggest` | `GET /shopee/suggest` | `region` (query String enum{my, sg, id, th, vn, ph, tw, br, mx, co, cl})<br>`keyword` (query String required) | `ApiKeyAuth` | `ShopeeSuggestResponse` |  |
