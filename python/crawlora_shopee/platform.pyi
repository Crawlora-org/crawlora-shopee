from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelShopeeSuggestResponseDoc = TypedDict('ModelShopeeSuggestResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopeeSuggestResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopeeSuggestResponse = TypedDict('ModelShopeeSuggestResponse', {
    'keyword': NotRequired[str],
    'region': NotRequired[str],
    'suggestions': NotRequired[list[str]],
}, total=False)

ModelShopeeShopsResponseDoc = TypedDict('ModelShopeeShopsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopeeShopsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopeeShopsResponse = TypedDict('ModelShopeeShopsResponse', {
    'limit': NotRequired[int],
    'offset': NotRequired[int],
    'region': NotRequired[str],
    'shops': NotRequired[list[ModelShopeeMallShop]],
    'total': NotRequired[int],
}, total=False)

ModelShopeeMallShop = TypedDict('ModelShopeeMallShop', {
    'brand_name': NotRequired[str],
    'ctime': NotRequired[int],
    'logo': NotRequired[str],
    'logo_pc': NotRequired[str],
    'name': NotRequired[str],
    'redirect_url': NotRequired[str],
    'shop_id': NotRequired[int],
    'shop_type': NotRequired[int],
    'user_id': NotRequired[int],
    'username': NotRequired[str],
}, total=False)

ModelShopeeShopInfoResponseDoc = TypedDict('ModelShopeeShopInfoResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopeeShopInfoResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopeeShopInfoResponse = TypedDict('ModelShopeeShopInfoResponse', {
    'description': NotRequired[str],
    'images': NotRequired[str],
    'is_mart': NotRequired[bool],
    'is_ship_from_overseas': NotRequired[bool],
    'label_ids': NotRequired[list[int]],
    'name': NotRequired[str],
    'official_shop': NotRequired[bool],
    'rating_star': NotRequired[float],
    'region': NotRequired[str],
    'shop_id': NotRequired[int],
    'shopee_verified': NotRequired[bool],
    'status': NotRequired[int],
    'user_id': NotRequired[int],
}, total=False)

ModelShopeeSearchHintsResponseDoc = TypedDict('ModelShopeeSearchHintsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopeeSearchHintsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopeeSearchHintsResponse = TypedDict('ModelShopeeSearchHintsResponse', {
    'algorithm': NotRequired[str],
    'hints': NotRequired[list[ModelShopeeSearchHint]],
    'keyword': NotRequired[str],
    'region': NotRequired[str],
    'search_keyword_type': NotRequired[int],
    'version': NotRequired[int],
}, total=False)

ModelShopeeSearchHint = TypedDict('ModelShopeeSearchHint', {
    'category_id': NotRequired[int],
    'category_name': NotRequired[str],
    'item_ids': NotRequired[list[int]],
    'keyword': NotRequired[str],
    'position': NotRequired[int],
    'record_type': NotRequired[int],
    'source_type': NotRequired[int],
}, total=False)

ModelShopeeSearchFiltersResponseDoc = TypedDict('ModelShopeeSearchFiltersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopeeSearchFiltersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopeeSearchFiltersResponse = TypedDict('ModelShopeeSearchFiltersResponse', {
    'category': NotRequired[str],
    'groups': NotRequired[list[ModelShopeeSearchFilterGroup]],
    'keyword': NotRequired[str],
    'region': NotRequired[str],
    'shortcuts': NotRequired[list[ModelShopeeSearchFilterOption]],
}, total=False)

ModelShopeeSearchFilterOption = TypedDict('ModelShopeeSearchFilterOption', {
    'display_name': NotRequired[str],
    'name': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelShopeeSearchFilterGroup = TypedDict('ModelShopeeSearchFilterGroup', {
    'display_name': NotRequired[str],
    'dynamic': NotRequired[bool],
    'name': NotRequired[str],
    'options': NotRequired[list[ModelShopeeSearchFilterOption]],
    'ui_type': NotRequired[int],
}, total=False)

ModelShopeePrefillsResponseDoc = TypedDict('ModelShopeePrefillsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopeePrefillsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopeePrefillsResponse = TypedDict('ModelShopeePrefillsResponse', {
    'prefills': NotRequired[list[ModelShopeePrefillItem]],
    'region': NotRequired[str],
}, total=False)

ModelShopeePrefillItem = TypedDict('ModelShopeePrefillItem', {
    'hint': NotRequired[str],
    'image': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelShopeeMallCategoriesResponseDoc = TypedDict('ModelShopeeMallCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopeeMallCategoriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopeeMallCategoriesResponse = TypedDict('ModelShopeeMallCategoriesResponse', {
    'categories': NotRequired[list[ModelShopeeMallCategory]],
    'region': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelShopeeMallCategory = TypedDict('ModelShopeeMallCategory', {
    'category_id': NotRequired[int],
    'image': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelShopeeLocationFiltersResponseDoc = TypedDict('ModelShopeeLocationFiltersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopeeLocationFiltersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopeeLocationFiltersResponse = TypedDict('ModelShopeeLocationFiltersResponse', {
    'groups': NotRequired[list[ModelShopeeLocationGroup]],
    'region': NotRequired[str],
}, total=False)

ModelShopeeLocationGroup = TypedDict('ModelShopeeLocationGroup', {
    'group': NotRequired[str],
    'group_name': NotRequired[str],
    'location_tag_ids': NotRequired[list[str]],
    'locations': NotRequired[list[str]],
    'translated_group': NotRequired[str],
    'translated_locations': NotRequired[list[str]],
}, total=False)

ModelShopeeHomeCategoriesResponseDoc = TypedDict('ModelShopeeHomeCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopeeHomeCategoriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopeeHomeCategoriesResponse = TypedDict('ModelShopeeHomeCategoriesResponse', {
    'categories': NotRequired[list[ModelShopeeHomeCategory]],
    'region': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelShopeeHomeCategory = TypedDict('ModelShopeeHomeCategory', {
    'category_id': NotRequired[int],
    'display_name': NotRequired[str],
    'image': NotRequired[str],
    'level': NotRequired[int],
    'name': NotRequired[str],
    'parent_category_id': NotRequired[int],
}, total=False)

ModelShopeeHomeResponseDoc = TypedDict('ModelShopeeHomeResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopeeHomeResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopeeHomeResponse = TypedDict('ModelShopeeHomeResponse', {
    'banners': NotRequired[list[ModelShopeeHomeBanner]],
    'campaigns': NotRequired[list[ModelShopeeHomeCampaign]],
    'components': NotRequired[list[str]],
    'flash_sale': NotRequired[list[ModelShopeeFlashSaleItem]],
    'live_sessions': NotRequired[list[ModelShopeeHomeLiveSession]],
    'prefills': NotRequired[list[str]],
    'region': NotRequired[str],
    'squares': NotRequired[list[ModelShopeeHomeSquare]],
}, total=False)

ModelShopeeHomeSquare = TypedDict('ModelShopeeHomeSquare', {
    'image': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelShopeeHomeLiveSession = TypedDict('ModelShopeeHomeLiveSession', {
    'cover': NotRequired[str],
    'session_id': NotRequired[int],
    'shop_id': NotRequired[int],
    'title': NotRequired[str],
    'view_count': NotRequired[int],
}, total=False)

ModelShopeeFlashSaleItem = TypedDict('ModelShopeeFlashSaleItem', {
    'category_ids': NotRequired[list[int]],
    'discount': NotRequired[str],
    'end_time': NotRequired[int],
    'flash_sale_stock': NotRequired[int],
    'historical_sold': NotRequired[int],
    'image': NotRequired[str],
    'item_id': NotRequired[int],
    'name': NotRequired[str],
    'official_shop': NotRequired[bool],
    'price': NotRequired[float],
    'price_before_discount': NotRequired[float],
    'promo_name': NotRequired[str],
    'rating': NotRequired[float],
    'rating_count': NotRequired[int],
    'shop_id': NotRequired[int],
    'shopee_choice': NotRequired[bool],
    'start_time': NotRequired[int],
    'stock': NotRequired[int],
    'tags': NotRequired[list[str]],
    'url': NotRequired[str],
}, total=False)

ModelShopeeHomeCampaign = TypedDict('ModelShopeeHomeCampaign', {
    'image': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelShopeeHomeBanner = TypedDict('ModelShopeeHomeBanner', {
    'image': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelShopeeFooterResponseDoc = TypedDict('ModelShopeeFooterResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopeeFooterResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopeeFooterResponse = TypedDict('ModelShopeeFooterResponse', {
    'blocks': NotRequired[list[ModelShopeeFooterBlock]],
    'layout_id': NotRequired[int],
    'layout_name': NotRequired[str],
    'mobile_blocks': NotRequired[list[ModelShopeeFooterBlock]],
    'region': NotRequired[str],
}, total=False)

ModelShopeeFooterBlock = TypedDict('ModelShopeeFooterBlock', {
    'sections': NotRequired[list[ModelShopeeFooterSection]],
}, total=False)

ModelShopeeFooterSection = TypedDict('ModelShopeeFooterSection', {
    'images': NotRequired[list[ModelShopeeFooterMedia]],
    'links': NotRequired[list[ModelShopeeFooterLink]],
    'qr': NotRequired[ModelShopeeFooterQr],
    'simple': NotRequired[ModelShopeeFooterSimple],
    'social_media': NotRequired[list[ModelShopeeFooterMedia]],
    'title': NotRequired[str],
    'type': NotRequired[int],
}, total=False)

ModelShopeeFooterMedia = TypedDict('ModelShopeeFooterMedia', {
    'image': NotRequired[str],
    'text': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelShopeeFooterSimple = TypedDict('ModelShopeeFooterSimple', {
    'image': NotRequired[str],
    'text': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelShopeeFooterQr = TypedDict('ModelShopeeFooterQr', {
    'extra_images': NotRequired[list[ModelShopeeFooterMedia]],
    'image': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelShopeeFooterLink = TypedDict('ModelShopeeFooterLink', {
    'text': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelShopeeFlashSaleResponseDoc = TypedDict('ModelShopeeFlashSaleResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopeeFlashSaleResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopeeFlashSaleResponse = TypedDict('ModelShopeeFlashSaleResponse', {
    'items': NotRequired[list[ModelShopeeFlashSaleItem]],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
    'region': NotRequired[str],
    'session': NotRequired[ModelShopeeFlashSaleSession],
}, total=False)

ModelShopeeFlashSaleSession = TypedDict('ModelShopeeFlashSaleSession', {
    'end_time': NotRequired[int],
    'promotion_id': NotRequired[int],
    'start_time': NotRequired[int],
    'status': NotRequired[int],
}, total=False)

ModelShopeeCategoryDetailResponseDoc = TypedDict('ModelShopeeCategoryDetailResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopeeCategoryDetailResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopeeCategoryDetailResponse = TypedDict('ModelShopeeCategoryDetailResponse', {
    'categories': NotRequired[list[ModelShopeeCategoryDetail]],
    'catids': NotRequired[list[int]],
    'region': NotRequired[str],
}, total=False)

ModelShopeeCategoryDetail = TypedDict('ModelShopeeCategoryDetail', {
    'category_id': NotRequired[int],
    'display_names': NotRequired[list[ModelShopeeLocalizedName]],
    'image': NotRequired[str],
    'level': NotRequired[int],
    'name': NotRequired[str],
    'parent_category_ids': NotRequired[list[int]],
}, total=False)

ModelShopeeLocalizedName = TypedDict('ModelShopeeLocalizedName', {
    'is_default': NotRequired[bool],
    'lang': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelShopeeCategoriesResponseDoc = TypedDict('ModelShopeeCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopeeCategoriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopeeCategoriesResponse = TypedDict('ModelShopeeCategoriesResponse', {
    'categories': NotRequired[list[ModelShopeeCategoryNode]],
    'region': NotRequired[str],
    'total_roots': NotRequired[int],
}, total=False)

ModelShopeeCategoryNode = TypedDict('ModelShopeeCategoryNode', {
    'category_id': NotRequired[int],
    'children': NotRequired[list[ModelShopeeCategoryNode]],
    'display_name': NotRequired[str],
    'image': NotRequired[str],
    'level': NotRequired[int],
    'name': NotRequired[str],
    'parent_category_id': NotRequired[int],
}, total=False)

ModelShopeeBannersResponseDoc = TypedDict('ModelShopeeBannersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopeeBannersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopeeBannersResponse = TypedDict('ModelShopeeBannersResponse', {
    'banners': NotRequired[list[ModelShopeeBanner]],
    'ratio': NotRequired[float],
    'region': NotRequired[str],
    'slot': NotRequired[str],
    'space_key': NotRequired[str],
}, total=False)

ModelShopeeBanner = TypedDict('ModelShopeeBanner', {
    'banner_id': NotRequired[int],
    'campaign_unit_id': NotRequired[int],
    'end_time': NotRequired[int],
    'image': NotRequired[str],
    'slot_id': NotRequired[int],
    'start_time': NotRequired[int],
    'url': NotRequired[str],
}, total=False)

ShopeeBannersResponse = ModelShopeeBannersResponseDoc
ShopeeBannersParams = TypedDict('ShopeeBannersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
    'slot': NotRequired[Literal['HOME_CAROUSEL_01', 'HOME_SKINNY_01', 'HOME_NUZ_CAROUSEL_01', 'HOME_FLOATING', 'HOME_POPUP_01', 'HOME_MALL_01']],
    'space_key': NotRequired[str],
}, total=False)

ShopeeCategoriesResponse = ModelShopeeCategoriesResponseDoc
ShopeeCategoriesParams = TypedDict('ShopeeCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
}, total=False)

ShopeeCategoryDetailResponse = ModelShopeeCategoryDetailResponseDoc
ShopeeCategoryDetailParams = TypedDict('ShopeeCategoryDetailParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
    'catids': Required[str],
}, total=False)

ShopeeFlashSaleResponse = ModelShopeeFlashSaleResponseDoc
ShopeeFlashSaleParams = TypedDict('ShopeeFlashSaleParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

ShopeeFooterResponse = ModelShopeeFooterResponseDoc
ShopeeFooterParams = TypedDict('ShopeeFooterParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
}, total=False)

ShopeeHomeResponse = ModelShopeeHomeResponseDoc
ShopeeHomeParams = TypedDict('ShopeeHomeParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
}, total=False)

ShopeeHomeCategoriesResponse = ModelShopeeHomeCategoriesResponseDoc
ShopeeHomeCategoriesParams = TypedDict('ShopeeHomeCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
}, total=False)

ShopeeLocationFiltersResponse = ModelShopeeLocationFiltersResponseDoc
ShopeeLocationFiltersParams = TypedDict('ShopeeLocationFiltersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
}, total=False)

ShopeeMallCategoriesResponse = ModelShopeeMallCategoriesResponseDoc
ShopeeMallCategoriesParams = TypedDict('ShopeeMallCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
}, total=False)

ShopeePrefillsResponse = ModelShopeePrefillsResponseDoc
ShopeePrefillsParams = TypedDict('ShopeePrefillsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
}, total=False)

ShopeeSearchFiltersResponse = ModelShopeeSearchFiltersResponseDoc
ShopeeSearchFiltersParams = TypedDict('ShopeeSearchFiltersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
    'keyword': NotRequired[str],
    'category': NotRequired[str],
}, total=False)

ShopeeSearchHintsResponse = ModelShopeeSearchHintsResponseDoc
ShopeeSearchHintsParams = TypedDict('ShopeeSearchHintsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
    'keyword': Required[str],
    'version': NotRequired[int],
}, total=False)

ShopeeShopInfoResponse = ModelShopeeShopInfoResponseDoc
ShopeeShopInfoParams = TypedDict('ShopeeShopInfoParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
    'shop_id': Required[int],
}, total=False)

ShopeeShopsResponse = ModelShopeeShopsResponseDoc
ShopeeShopsParams = TypedDict('ShopeeShopsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

ShopeeSuggestResponse = ModelShopeeSuggestResponseDoc
ShopeeSuggestParams = TypedDict('ShopeeSuggestParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
    'keyword': Required[str],
}, total=False)

class ShopeeGroup:
    @overload
    def banners(self, **params: Unpack[ShopeeBannersStreamParams]) -> BinaryIO: ...
    @overload
    def banners(self, **params: Unpack[ShopeeBannersTextResponseParams]) -> str: ...
    @overload
    def banners(self, **params: Unpack[ShopeeBannersDefaultParams]) -> ShopeeBannersResponse: ...
    @overload
    def categories(self, **params: Unpack[ShopeeCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[ShopeeCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[ShopeeCategoriesDefaultParams]) -> ShopeeCategoriesResponse: ...
    @overload
    def category_detail(self, **params: Unpack[ShopeeCategoryDetailStreamParams]) -> BinaryIO: ...
    @overload
    def category_detail(self, **params: Unpack[ShopeeCategoryDetailTextResponseParams]) -> str: ...
    @overload
    def category_detail(self, **params: Unpack[ShopeeCategoryDetailDefaultParams]) -> ShopeeCategoryDetailResponse: ...
    @overload
    def flash_sale(self, **params: Unpack[ShopeeFlashSaleStreamParams]) -> BinaryIO: ...
    @overload
    def flash_sale(self, **params: Unpack[ShopeeFlashSaleTextResponseParams]) -> str: ...
    @overload
    def flash_sale(self, **params: Unpack[ShopeeFlashSaleDefaultParams]) -> ShopeeFlashSaleResponse: ...
    @overload
    def footer(self, **params: Unpack[ShopeeFooterStreamParams]) -> BinaryIO: ...
    @overload
    def footer(self, **params: Unpack[ShopeeFooterTextResponseParams]) -> str: ...
    @overload
    def footer(self, **params: Unpack[ShopeeFooterDefaultParams]) -> ShopeeFooterResponse: ...
    @overload
    def home(self, **params: Unpack[ShopeeHomeStreamParams]) -> BinaryIO: ...
    @overload
    def home(self, **params: Unpack[ShopeeHomeTextResponseParams]) -> str: ...
    @overload
    def home(self, **params: Unpack[ShopeeHomeDefaultParams]) -> ShopeeHomeResponse: ...
    @overload
    def home_categories(self, **params: Unpack[ShopeeHomeCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def home_categories(self, **params: Unpack[ShopeeHomeCategoriesTextResponseParams]) -> str: ...
    @overload
    def home_categories(self, **params: Unpack[ShopeeHomeCategoriesDefaultParams]) -> ShopeeHomeCategoriesResponse: ...
    @overload
    def location_filters(self, **params: Unpack[ShopeeLocationFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def location_filters(self, **params: Unpack[ShopeeLocationFiltersTextResponseParams]) -> str: ...
    @overload
    def location_filters(self, **params: Unpack[ShopeeLocationFiltersDefaultParams]) -> ShopeeLocationFiltersResponse: ...
    @overload
    def mall_categories(self, **params: Unpack[ShopeeMallCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def mall_categories(self, **params: Unpack[ShopeeMallCategoriesTextResponseParams]) -> str: ...
    @overload
    def mall_categories(self, **params: Unpack[ShopeeMallCategoriesDefaultParams]) -> ShopeeMallCategoriesResponse: ...
    @overload
    def prefills(self, **params: Unpack[ShopeePrefillsStreamParams]) -> BinaryIO: ...
    @overload
    def prefills(self, **params: Unpack[ShopeePrefillsTextResponseParams]) -> str: ...
    @overload
    def prefills(self, **params: Unpack[ShopeePrefillsDefaultParams]) -> ShopeePrefillsResponse: ...
    @overload
    def search_filters(self, **params: Unpack[ShopeeSearchFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def search_filters(self, **params: Unpack[ShopeeSearchFiltersTextResponseParams]) -> str: ...
    @overload
    def search_filters(self, **params: Unpack[ShopeeSearchFiltersDefaultParams]) -> ShopeeSearchFiltersResponse: ...
    @overload
    def search_hints(self, **params: Unpack[ShopeeSearchHintsStreamParams]) -> BinaryIO: ...
    @overload
    def search_hints(self, **params: Unpack[ShopeeSearchHintsTextResponseParams]) -> str: ...
    @overload
    def search_hints(self, **params: Unpack[ShopeeSearchHintsDefaultParams]) -> ShopeeSearchHintsResponse: ...
    @overload
    def shop_info(self, **params: Unpack[ShopeeShopInfoStreamParams]) -> BinaryIO: ...
    @overload
    def shop_info(self, **params: Unpack[ShopeeShopInfoTextResponseParams]) -> str: ...
    @overload
    def shop_info(self, **params: Unpack[ShopeeShopInfoDefaultParams]) -> ShopeeShopInfoResponse: ...
    @overload
    def shops(self, **params: Unpack[ShopeeShopsStreamParams]) -> BinaryIO: ...
    @overload
    def shops(self, **params: Unpack[ShopeeShopsTextResponseParams]) -> str: ...
    @overload
    def shops(self, **params: Unpack[ShopeeShopsDefaultParams]) -> ShopeeShopsResponse: ...
    @overload
    def suggest(self, **params: Unpack[ShopeeSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def suggest(self, **params: Unpack[ShopeeSuggestTextResponseParams]) -> str: ...
    @overload
    def suggest(self, **params: Unpack[ShopeeSuggestDefaultParams]) -> ShopeeSuggestResponse: ...

OperationId = Literal[
    'shopee-banners',
    'shopee-categories',
    'shopee-category-detail',
    'shopee-flash-sale',
    'shopee-footer',
    'shopee-home',
    'shopee-home-categories',
    'shopee-location-filters',
    'shopee-mall-categories',
    'shopee-prefills',
    'shopee-search-filters',
    'shopee-search-hints',
    'shopee-shop-info',
    'shopee-shops',
    'shopee-suggest',
]

class CrawloraClient:
    shopee: ShopeeGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shopee-banners'],
        params: ShopeeBannersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopeeBannersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shopee-categories'],
        params: ShopeeCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopeeCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shopee-category-detail'],
        params: ShopeeCategoryDetailParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopeeCategoryDetailResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shopee-flash-sale'],
        params: ShopeeFlashSaleParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopeeFlashSaleResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shopee-footer'],
        params: ShopeeFooterParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopeeFooterResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shopee-home'],
        params: ShopeeHomeParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopeeHomeResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shopee-home-categories'],
        params: ShopeeHomeCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopeeHomeCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shopee-location-filters'],
        params: ShopeeLocationFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopeeLocationFiltersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shopee-mall-categories'],
        params: ShopeeMallCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopeeMallCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shopee-prefills'],
        params: ShopeePrefillsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopeePrefillsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shopee-search-filters'],
        params: ShopeeSearchFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopeeSearchFiltersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shopee-search-hints'],
        params: ShopeeSearchHintsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopeeSearchHintsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shopee-shop-info'],
        params: ShopeeShopInfoParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopeeShopInfoResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shopee-shops'],
        params: ShopeeShopsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopeeShopsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shopee-suggest'],
        params: ShopeeSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopeeSuggestResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['shopee-banners'],
        params: ShopeeBannersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopeeBannersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shopee-categories'],
        params: ShopeeCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopeeCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shopee-category-detail'],
        params: ShopeeCategoryDetailParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopeeCategoryDetailResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shopee-flash-sale'],
        params: ShopeeFlashSaleParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopeeFlashSaleResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shopee-footer'],
        params: ShopeeFooterParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopeeFooterResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shopee-home'],
        params: ShopeeHomeParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopeeHomeResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shopee-home-categories'],
        params: ShopeeHomeCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopeeHomeCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shopee-location-filters'],
        params: ShopeeLocationFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopeeLocationFiltersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shopee-mall-categories'],
        params: ShopeeMallCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopeeMallCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shopee-prefills'],
        params: ShopeePrefillsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopeePrefillsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shopee-search-filters'],
        params: ShopeeSearchFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopeeSearchFiltersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shopee-search-hints'],
        params: ShopeeSearchHintsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopeeSearchHintsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shopee-shop-info'],
        params: ShopeeShopInfoParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopeeShopInfoResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shopee-shops'],
        params: ShopeeShopsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopeeShopsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shopee-suggest'],
        params: ShopeeSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopeeSuggestResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class ShopeeClient(CrawloraClient):
    def __enter__(self) -> ShopeeClient: ...
    @overload
    def banners(self, **params: Unpack[ShopeeBannersStreamParams]) -> BinaryIO: ...
    @overload
    def banners(self, **params: Unpack[ShopeeBannersTextResponseParams]) -> str: ...
    @overload
    def banners(self, **params: Unpack[ShopeeBannersDefaultParams]) -> ShopeeBannersResponse: ...
    @overload
    def categories(self, **params: Unpack[ShopeeCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[ShopeeCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[ShopeeCategoriesDefaultParams]) -> ShopeeCategoriesResponse: ...
    @overload
    def category_detail(self, **params: Unpack[ShopeeCategoryDetailStreamParams]) -> BinaryIO: ...
    @overload
    def category_detail(self, **params: Unpack[ShopeeCategoryDetailTextResponseParams]) -> str: ...
    @overload
    def category_detail(self, **params: Unpack[ShopeeCategoryDetailDefaultParams]) -> ShopeeCategoryDetailResponse: ...
    @overload
    def flash_sale(self, **params: Unpack[ShopeeFlashSaleStreamParams]) -> BinaryIO: ...
    @overload
    def flash_sale(self, **params: Unpack[ShopeeFlashSaleTextResponseParams]) -> str: ...
    @overload
    def flash_sale(self, **params: Unpack[ShopeeFlashSaleDefaultParams]) -> ShopeeFlashSaleResponse: ...
    @overload
    def footer(self, **params: Unpack[ShopeeFooterStreamParams]) -> BinaryIO: ...
    @overload
    def footer(self, **params: Unpack[ShopeeFooterTextResponseParams]) -> str: ...
    @overload
    def footer(self, **params: Unpack[ShopeeFooterDefaultParams]) -> ShopeeFooterResponse: ...
    @overload
    def home(self, **params: Unpack[ShopeeHomeStreamParams]) -> BinaryIO: ...
    @overload
    def home(self, **params: Unpack[ShopeeHomeTextResponseParams]) -> str: ...
    @overload
    def home(self, **params: Unpack[ShopeeHomeDefaultParams]) -> ShopeeHomeResponse: ...
    @overload
    def home_categories(self, **params: Unpack[ShopeeHomeCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def home_categories(self, **params: Unpack[ShopeeHomeCategoriesTextResponseParams]) -> str: ...
    @overload
    def home_categories(self, **params: Unpack[ShopeeHomeCategoriesDefaultParams]) -> ShopeeHomeCategoriesResponse: ...
    @overload
    def location_filters(self, **params: Unpack[ShopeeLocationFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def location_filters(self, **params: Unpack[ShopeeLocationFiltersTextResponseParams]) -> str: ...
    @overload
    def location_filters(self, **params: Unpack[ShopeeLocationFiltersDefaultParams]) -> ShopeeLocationFiltersResponse: ...
    @overload
    def mall_categories(self, **params: Unpack[ShopeeMallCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def mall_categories(self, **params: Unpack[ShopeeMallCategoriesTextResponseParams]) -> str: ...
    @overload
    def mall_categories(self, **params: Unpack[ShopeeMallCategoriesDefaultParams]) -> ShopeeMallCategoriesResponse: ...
    @overload
    def prefills(self, **params: Unpack[ShopeePrefillsStreamParams]) -> BinaryIO: ...
    @overload
    def prefills(self, **params: Unpack[ShopeePrefillsTextResponseParams]) -> str: ...
    @overload
    def prefills(self, **params: Unpack[ShopeePrefillsDefaultParams]) -> ShopeePrefillsResponse: ...
    @overload
    def search_filters(self, **params: Unpack[ShopeeSearchFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def search_filters(self, **params: Unpack[ShopeeSearchFiltersTextResponseParams]) -> str: ...
    @overload
    def search_filters(self, **params: Unpack[ShopeeSearchFiltersDefaultParams]) -> ShopeeSearchFiltersResponse: ...
    @overload
    def search_hints(self, **params: Unpack[ShopeeSearchHintsStreamParams]) -> BinaryIO: ...
    @overload
    def search_hints(self, **params: Unpack[ShopeeSearchHintsTextResponseParams]) -> str: ...
    @overload
    def search_hints(self, **params: Unpack[ShopeeSearchHintsDefaultParams]) -> ShopeeSearchHintsResponse: ...
    @overload
    def shop_info(self, **params: Unpack[ShopeeShopInfoStreamParams]) -> BinaryIO: ...
    @overload
    def shop_info(self, **params: Unpack[ShopeeShopInfoTextResponseParams]) -> str: ...
    @overload
    def shop_info(self, **params: Unpack[ShopeeShopInfoDefaultParams]) -> ShopeeShopInfoResponse: ...
    @overload
    def shops(self, **params: Unpack[ShopeeShopsStreamParams]) -> BinaryIO: ...
    @overload
    def shops(self, **params: Unpack[ShopeeShopsTextResponseParams]) -> str: ...
    @overload
    def shops(self, **params: Unpack[ShopeeShopsDefaultParams]) -> ShopeeShopsResponse: ...
    @overload
    def suggest(self, **params: Unpack[ShopeeSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def suggest(self, **params: Unpack[ShopeeSuggestTextResponseParams]) -> str: ...
    @overload
    def suggest(self, **params: Unpack[ShopeeSuggestDefaultParams]) -> ShopeeSuggestResponse: ...

class AsyncShopeeClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncShopeeClient: ...
    shopee: _AsyncShopeeGroup
    @overload
    async def banners(self, **params: Unpack[ShopeeBannersStreamParams]) -> BinaryIO: ...
    @overload
    async def banners(self, **params: Unpack[ShopeeBannersTextResponseParams]) -> str: ...
    @overload
    async def banners(self, **params: Unpack[ShopeeBannersDefaultParams]) -> ShopeeBannersResponse: ...
    @overload
    async def categories(self, **params: Unpack[ShopeeCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[ShopeeCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[ShopeeCategoriesDefaultParams]) -> ShopeeCategoriesResponse: ...
    @overload
    async def category_detail(self, **params: Unpack[ShopeeCategoryDetailStreamParams]) -> BinaryIO: ...
    @overload
    async def category_detail(self, **params: Unpack[ShopeeCategoryDetailTextResponseParams]) -> str: ...
    @overload
    async def category_detail(self, **params: Unpack[ShopeeCategoryDetailDefaultParams]) -> ShopeeCategoryDetailResponse: ...
    @overload
    async def flash_sale(self, **params: Unpack[ShopeeFlashSaleStreamParams]) -> BinaryIO: ...
    @overload
    async def flash_sale(self, **params: Unpack[ShopeeFlashSaleTextResponseParams]) -> str: ...
    @overload
    async def flash_sale(self, **params: Unpack[ShopeeFlashSaleDefaultParams]) -> ShopeeFlashSaleResponse: ...
    @overload
    async def footer(self, **params: Unpack[ShopeeFooterStreamParams]) -> BinaryIO: ...
    @overload
    async def footer(self, **params: Unpack[ShopeeFooterTextResponseParams]) -> str: ...
    @overload
    async def footer(self, **params: Unpack[ShopeeFooterDefaultParams]) -> ShopeeFooterResponse: ...
    @overload
    async def home(self, **params: Unpack[ShopeeHomeStreamParams]) -> BinaryIO: ...
    @overload
    async def home(self, **params: Unpack[ShopeeHomeTextResponseParams]) -> str: ...
    @overload
    async def home(self, **params: Unpack[ShopeeHomeDefaultParams]) -> ShopeeHomeResponse: ...
    @overload
    async def home_categories(self, **params: Unpack[ShopeeHomeCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def home_categories(self, **params: Unpack[ShopeeHomeCategoriesTextResponseParams]) -> str: ...
    @overload
    async def home_categories(self, **params: Unpack[ShopeeHomeCategoriesDefaultParams]) -> ShopeeHomeCategoriesResponse: ...
    @overload
    async def location_filters(self, **params: Unpack[ShopeeLocationFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def location_filters(self, **params: Unpack[ShopeeLocationFiltersTextResponseParams]) -> str: ...
    @overload
    async def location_filters(self, **params: Unpack[ShopeeLocationFiltersDefaultParams]) -> ShopeeLocationFiltersResponse: ...
    @overload
    async def mall_categories(self, **params: Unpack[ShopeeMallCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def mall_categories(self, **params: Unpack[ShopeeMallCategoriesTextResponseParams]) -> str: ...
    @overload
    async def mall_categories(self, **params: Unpack[ShopeeMallCategoriesDefaultParams]) -> ShopeeMallCategoriesResponse: ...
    @overload
    async def prefills(self, **params: Unpack[ShopeePrefillsStreamParams]) -> BinaryIO: ...
    @overload
    async def prefills(self, **params: Unpack[ShopeePrefillsTextResponseParams]) -> str: ...
    @overload
    async def prefills(self, **params: Unpack[ShopeePrefillsDefaultParams]) -> ShopeePrefillsResponse: ...
    @overload
    async def search_filters(self, **params: Unpack[ShopeeSearchFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def search_filters(self, **params: Unpack[ShopeeSearchFiltersTextResponseParams]) -> str: ...
    @overload
    async def search_filters(self, **params: Unpack[ShopeeSearchFiltersDefaultParams]) -> ShopeeSearchFiltersResponse: ...
    @overload
    async def search_hints(self, **params: Unpack[ShopeeSearchHintsStreamParams]) -> BinaryIO: ...
    @overload
    async def search_hints(self, **params: Unpack[ShopeeSearchHintsTextResponseParams]) -> str: ...
    @overload
    async def search_hints(self, **params: Unpack[ShopeeSearchHintsDefaultParams]) -> ShopeeSearchHintsResponse: ...
    @overload
    async def shop_info(self, **params: Unpack[ShopeeShopInfoStreamParams]) -> BinaryIO: ...
    @overload
    async def shop_info(self, **params: Unpack[ShopeeShopInfoTextResponseParams]) -> str: ...
    @overload
    async def shop_info(self, **params: Unpack[ShopeeShopInfoDefaultParams]) -> ShopeeShopInfoResponse: ...
    @overload
    async def shops(self, **params: Unpack[ShopeeShopsStreamParams]) -> BinaryIO: ...
    @overload
    async def shops(self, **params: Unpack[ShopeeShopsTextResponseParams]) -> str: ...
    @overload
    async def shops(self, **params: Unpack[ShopeeShopsDefaultParams]) -> ShopeeShopsResponse: ...
    @overload
    async def suggest(self, **params: Unpack[ShopeeSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def suggest(self, **params: Unpack[ShopeeSuggestTextResponseParams]) -> str: ...
    @overload
    async def suggest(self, **params: Unpack[ShopeeSuggestDefaultParams]) -> ShopeeSuggestResponse: ...

class _AsyncShopeeGroup:
    @overload
    async def banners(self, **params: Unpack[ShopeeBannersStreamParams]) -> BinaryIO: ...
    @overload
    async def banners(self, **params: Unpack[ShopeeBannersTextResponseParams]) -> str: ...
    @overload
    async def banners(self, **params: Unpack[ShopeeBannersDefaultParams]) -> ShopeeBannersResponse: ...
    @overload
    async def categories(self, **params: Unpack[ShopeeCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[ShopeeCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[ShopeeCategoriesDefaultParams]) -> ShopeeCategoriesResponse: ...
    @overload
    async def category_detail(self, **params: Unpack[ShopeeCategoryDetailStreamParams]) -> BinaryIO: ...
    @overload
    async def category_detail(self, **params: Unpack[ShopeeCategoryDetailTextResponseParams]) -> str: ...
    @overload
    async def category_detail(self, **params: Unpack[ShopeeCategoryDetailDefaultParams]) -> ShopeeCategoryDetailResponse: ...
    @overload
    async def flash_sale(self, **params: Unpack[ShopeeFlashSaleStreamParams]) -> BinaryIO: ...
    @overload
    async def flash_sale(self, **params: Unpack[ShopeeFlashSaleTextResponseParams]) -> str: ...
    @overload
    async def flash_sale(self, **params: Unpack[ShopeeFlashSaleDefaultParams]) -> ShopeeFlashSaleResponse: ...
    @overload
    async def footer(self, **params: Unpack[ShopeeFooterStreamParams]) -> BinaryIO: ...
    @overload
    async def footer(self, **params: Unpack[ShopeeFooterTextResponseParams]) -> str: ...
    @overload
    async def footer(self, **params: Unpack[ShopeeFooterDefaultParams]) -> ShopeeFooterResponse: ...
    @overload
    async def home(self, **params: Unpack[ShopeeHomeStreamParams]) -> BinaryIO: ...
    @overload
    async def home(self, **params: Unpack[ShopeeHomeTextResponseParams]) -> str: ...
    @overload
    async def home(self, **params: Unpack[ShopeeHomeDefaultParams]) -> ShopeeHomeResponse: ...
    @overload
    async def home_categories(self, **params: Unpack[ShopeeHomeCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def home_categories(self, **params: Unpack[ShopeeHomeCategoriesTextResponseParams]) -> str: ...
    @overload
    async def home_categories(self, **params: Unpack[ShopeeHomeCategoriesDefaultParams]) -> ShopeeHomeCategoriesResponse: ...
    @overload
    async def location_filters(self, **params: Unpack[ShopeeLocationFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def location_filters(self, **params: Unpack[ShopeeLocationFiltersTextResponseParams]) -> str: ...
    @overload
    async def location_filters(self, **params: Unpack[ShopeeLocationFiltersDefaultParams]) -> ShopeeLocationFiltersResponse: ...
    @overload
    async def mall_categories(self, **params: Unpack[ShopeeMallCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def mall_categories(self, **params: Unpack[ShopeeMallCategoriesTextResponseParams]) -> str: ...
    @overload
    async def mall_categories(self, **params: Unpack[ShopeeMallCategoriesDefaultParams]) -> ShopeeMallCategoriesResponse: ...
    @overload
    async def prefills(self, **params: Unpack[ShopeePrefillsStreamParams]) -> BinaryIO: ...
    @overload
    async def prefills(self, **params: Unpack[ShopeePrefillsTextResponseParams]) -> str: ...
    @overload
    async def prefills(self, **params: Unpack[ShopeePrefillsDefaultParams]) -> ShopeePrefillsResponse: ...
    @overload
    async def search_filters(self, **params: Unpack[ShopeeSearchFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def search_filters(self, **params: Unpack[ShopeeSearchFiltersTextResponseParams]) -> str: ...
    @overload
    async def search_filters(self, **params: Unpack[ShopeeSearchFiltersDefaultParams]) -> ShopeeSearchFiltersResponse: ...
    @overload
    async def search_hints(self, **params: Unpack[ShopeeSearchHintsStreamParams]) -> BinaryIO: ...
    @overload
    async def search_hints(self, **params: Unpack[ShopeeSearchHintsTextResponseParams]) -> str: ...
    @overload
    async def search_hints(self, **params: Unpack[ShopeeSearchHintsDefaultParams]) -> ShopeeSearchHintsResponse: ...
    @overload
    async def shop_info(self, **params: Unpack[ShopeeShopInfoStreamParams]) -> BinaryIO: ...
    @overload
    async def shop_info(self, **params: Unpack[ShopeeShopInfoTextResponseParams]) -> str: ...
    @overload
    async def shop_info(self, **params: Unpack[ShopeeShopInfoDefaultParams]) -> ShopeeShopInfoResponse: ...
    @overload
    async def shops(self, **params: Unpack[ShopeeShopsStreamParams]) -> BinaryIO: ...
    @overload
    async def shops(self, **params: Unpack[ShopeeShopsTextResponseParams]) -> str: ...
    @overload
    async def shops(self, **params: Unpack[ShopeeShopsDefaultParams]) -> ShopeeShopsResponse: ...
    @overload
    async def suggest(self, **params: Unpack[ShopeeSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def suggest(self, **params: Unpack[ShopeeSuggestTextResponseParams]) -> str: ...
    @overload
    async def suggest(self, **params: Unpack[ShopeeSuggestDefaultParams]) -> ShopeeSuggestResponse: ...

ShopeeBannersDefaultParams = TypedDict('ShopeeBannersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
    'slot': NotRequired[Literal['HOME_CAROUSEL_01', 'HOME_SKINNY_01', 'HOME_NUZ_CAROUSEL_01', 'HOME_FLOATING', 'HOME_POPUP_01', 'HOME_MALL_01']],
    'space_key': NotRequired[str],
}, total=False)

ShopeeBannersTextResponseParams = TypedDict('ShopeeBannersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
    'slot': NotRequired[Literal['HOME_CAROUSEL_01', 'HOME_SKINNY_01', 'HOME_NUZ_CAROUSEL_01', 'HOME_FLOATING', 'HOME_POPUP_01', 'HOME_MALL_01']],
    'space_key': NotRequired[str],
}, total=False)

ShopeeBannersStreamParams = TypedDict('ShopeeBannersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
    'slot': NotRequired[Literal['HOME_CAROUSEL_01', 'HOME_SKINNY_01', 'HOME_NUZ_CAROUSEL_01', 'HOME_FLOATING', 'HOME_POPUP_01', 'HOME_MALL_01']],
    'space_key': NotRequired[str],
}, total=False)

ShopeeCategoriesDefaultParams = TypedDict('ShopeeCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
}, total=False)

ShopeeCategoriesTextResponseParams = TypedDict('ShopeeCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
}, total=False)

ShopeeCategoriesStreamParams = TypedDict('ShopeeCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
}, total=False)

ShopeeCategoryDetailDefaultParams = TypedDict('ShopeeCategoryDetailDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
    'catids': Required[str],
}, total=False)

ShopeeCategoryDetailTextResponseParams = TypedDict('ShopeeCategoryDetailTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
    'catids': Required[str],
}, total=False)

ShopeeCategoryDetailStreamParams = TypedDict('ShopeeCategoryDetailStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
    'catids': Required[str],
}, total=False)

ShopeeFlashSaleDefaultParams = TypedDict('ShopeeFlashSaleDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

ShopeeFlashSaleTextResponseParams = TypedDict('ShopeeFlashSaleTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

ShopeeFlashSaleStreamParams = TypedDict('ShopeeFlashSaleStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

ShopeeFooterDefaultParams = TypedDict('ShopeeFooterDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
}, total=False)

ShopeeFooterTextResponseParams = TypedDict('ShopeeFooterTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
}, total=False)

ShopeeFooterStreamParams = TypedDict('ShopeeFooterStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
}, total=False)

ShopeeHomeDefaultParams = TypedDict('ShopeeHomeDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
}, total=False)

ShopeeHomeTextResponseParams = TypedDict('ShopeeHomeTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
}, total=False)

ShopeeHomeStreamParams = TypedDict('ShopeeHomeStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
}, total=False)

ShopeeHomeCategoriesDefaultParams = TypedDict('ShopeeHomeCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
}, total=False)

ShopeeHomeCategoriesTextResponseParams = TypedDict('ShopeeHomeCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
}, total=False)

ShopeeHomeCategoriesStreamParams = TypedDict('ShopeeHomeCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
}, total=False)

ShopeeLocationFiltersDefaultParams = TypedDict('ShopeeLocationFiltersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
}, total=False)

ShopeeLocationFiltersTextResponseParams = TypedDict('ShopeeLocationFiltersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
}, total=False)

ShopeeLocationFiltersStreamParams = TypedDict('ShopeeLocationFiltersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
}, total=False)

ShopeeMallCategoriesDefaultParams = TypedDict('ShopeeMallCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
}, total=False)

ShopeeMallCategoriesTextResponseParams = TypedDict('ShopeeMallCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
}, total=False)

ShopeeMallCategoriesStreamParams = TypedDict('ShopeeMallCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
}, total=False)

ShopeePrefillsDefaultParams = TypedDict('ShopeePrefillsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
}, total=False)

ShopeePrefillsTextResponseParams = TypedDict('ShopeePrefillsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
}, total=False)

ShopeePrefillsStreamParams = TypedDict('ShopeePrefillsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
}, total=False)

ShopeeSearchFiltersDefaultParams = TypedDict('ShopeeSearchFiltersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
    'keyword': NotRequired[str],
    'category': NotRequired[str],
}, total=False)

ShopeeSearchFiltersTextResponseParams = TypedDict('ShopeeSearchFiltersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
    'keyword': NotRequired[str],
    'category': NotRequired[str],
}, total=False)

ShopeeSearchFiltersStreamParams = TypedDict('ShopeeSearchFiltersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
    'keyword': NotRequired[str],
    'category': NotRequired[str],
}, total=False)

ShopeeSearchHintsDefaultParams = TypedDict('ShopeeSearchHintsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
    'keyword': Required[str],
    'version': NotRequired[int],
}, total=False)

ShopeeSearchHintsTextResponseParams = TypedDict('ShopeeSearchHintsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
    'keyword': Required[str],
    'version': NotRequired[int],
}, total=False)

ShopeeSearchHintsStreamParams = TypedDict('ShopeeSearchHintsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
    'keyword': Required[str],
    'version': NotRequired[int],
}, total=False)

ShopeeShopInfoDefaultParams = TypedDict('ShopeeShopInfoDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
    'shop_id': Required[int],
}, total=False)

ShopeeShopInfoTextResponseParams = TypedDict('ShopeeShopInfoTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
    'shop_id': Required[int],
}, total=False)

ShopeeShopInfoStreamParams = TypedDict('ShopeeShopInfoStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
    'shop_id': Required[int],
}, total=False)

ShopeeShopsDefaultParams = TypedDict('ShopeeShopsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

ShopeeShopsTextResponseParams = TypedDict('ShopeeShopsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

ShopeeShopsStreamParams = TypedDict('ShopeeShopsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

ShopeeSuggestDefaultParams = TypedDict('ShopeeSuggestDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
    'keyword': Required[str],
}, total=False)

ShopeeSuggestTextResponseParams = TypedDict('ShopeeSuggestTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
    'keyword': Required[str],
}, total=False)

ShopeeSuggestStreamParams = TypedDict('ShopeeSuggestStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'region': NotRequired[Literal['my', 'sg', 'id', 'th', 'vn', 'ph', 'tw', 'br', 'mx', 'co', 'cl']],
    'keyword': Required[str],
}, total=False)
