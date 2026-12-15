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

ModelFanaticscollectTrendingSearchesResponseDoc = TypedDict('ModelFanaticscollectTrendingSearchesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelFanaticscollectTrendingSearchesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelFanaticscollectTrendingSearchesResponse = TypedDict('ModelFanaticscollectTrendingSearchesResponse', {
    'terms': NotRequired[list[str]],
}, total=False)

ModelFanaticscollectSoldItemsResponseDoc = TypedDict('ModelFanaticscollectSoldItemsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelFanaticscollectSoldItemsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelFanaticscollectSoldItemsResponse = TypedDict('ModelFanaticscollectSoldItemsResponse', {
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'results': NotRequired[list[ModelFanaticscollectSoldItem]],
    'total': NotRequired[int],
    'total_pages': NotRequired[int],
}, total=False)

ModelFanaticscollectSoldItem = TypedDict('ModelFanaticscollectSoldItem', {
    'category': NotRequired[str],
    'eye_appeal_grade': NotRequired[str],
    'grade': NotRequired[float],
    'grading_service': NotRequired[str],
    'id': NotRequired[str],
    'image_medium': NotRequired[str],
    'image_thumbnail': NotRequired[str],
    'listing_id': NotRequired[str],
    'marketplace': NotRequired[str],
    'purchase_price': NotRequired[ModelFanaticscollectMoney],
    'serial': NotRequired[str],
    'sold_date': NotRequired[str],
    'subtitle': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'year': NotRequired[int],
}, total=False)

ModelFanaticscollectMoney = TypedDict('ModelFanaticscollectMoney', {
    'amount': NotRequired[float],
    'currency': NotRequired[str],
}, total=False)

ModelFanaticscollectSearchResponseDoc = TypedDict('ModelFanaticscollectSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelFanaticscollectSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelFanaticscollectSearchResponse = TypedDict('ModelFanaticscollectSearchResponse', {
    'extras': NotRequired[dict[str, Any]],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'query': NotRequired[str],
    'results': NotRequired[list[ModelFanaticscollectSearchResult]],
    'total': NotRequired[int],
    'total_pages': NotRequired[int],
}, total=False)

ModelFanaticscollectSearchResult = TypedDict('ModelFanaticscollectSearchResult', {
    'allow_offers': NotRequired[bool],
    'asking_price': NotRequired[ModelFanaticscollectMoney],
    'auction_name': NotRequired[str],
    'auction_urn': NotRequired[str],
    'brand': NotRequired[str],
    'card_number': NotRequired[str],
    'category_parent': NotRequired[str],
    'certified_seller': NotRequired[str],
    'current_price': NotRequired[ModelFanaticscollectMoney],
    'extras': NotRequired[dict[str, Any]],
    'fanatics_authentic': NotRequired[bool],
    'favorited_count': NotRequired[int],
    'grade': NotRequired[float],
    'grading_service': NotRequired[str],
    'great_price': NotRequired[bool],
    'has_offers': NotRequired[bool],
    'id': NotRequired[str],
    'image_primary': NotRequired[str],
    'image_secondary': NotRequired[str],
    'lot_number': NotRequired[str],
    'marketplace': NotRequired[str],
    'seller_id': NotRequired[str],
    'serial': NotRequired[str],
    'status': NotRequired[str],
    'sub_categories': NotRequired[list[str]],
    'subtitle': NotRequired[str],
    'teams': NotRequired[list[str]],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'year': NotRequired[int],
}, total=False)

ModelFanaticscollectNewsroomFiltersResponse = TypedDict('ModelFanaticscollectNewsroomFiltersResponse', {
    'categories': NotRequired[list[ModelFanaticscollectNewsroomFilter]],
    'sorts': NotRequired[list[ModelFanaticscollectNewsroomSort]],
    'tags': NotRequired[list[ModelFanaticscollectNewsroomFilter]],
}, total=False)

ModelFanaticscollectNewsroomFilter = TypedDict('ModelFanaticscollectNewsroomFilter', {
    'id': NotRequired[int],
    'name': NotRequired[str],
}, total=False)

ModelFanaticscollectNewsroomSort = TypedDict('ModelFanaticscollectNewsroomSort', {
    'key': NotRequired[Literal['newest', 'oldest']],
    'label': NotRequired[str],
}, total=False)

ModelFanaticscollectNewsroomResponse = TypedDict('ModelFanaticscollectNewsroomResponse', {
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'posts': NotRequired[list[ModelFanaticscollectNewsroomPost]],
    'total': NotRequired[int],
    'total_pages': NotRequired[int],
}, total=False)

ModelFanaticscollectNewsroomPost = TypedDict('ModelFanaticscollectNewsroomPost', {
    'category': NotRequired[str],
    'id': NotRequired[int],
    'image_url': NotRequired[str],
    'published_at': NotRequired[str],
    'thumbnail_url': NotRequired[str],
    'title': NotRequired[str],
    'type': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelFanaticscollectListingResponseDoc = TypedDict('ModelFanaticscollectListingResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelFanaticscollectListing],
    'msg': NotRequired[str],
}, total=False)

ModelFanaticscollectListing = TypedDict('ModelFanaticscollectListing', {
    'asking_price': NotRequired[ModelFanaticscollectMoney],
    'auction': NotRequired[ModelFanaticscollectAuction],
    'bid_count': NotRequired[int],
    'card_ladder': NotRequired[ModelFanaticscollectCardLadderEstimate],
    'certified_seller': NotRequired[str],
    'current_bid': NotRequired[ModelFanaticscollectMoney],
    'default_item_description': NotRequired[str],
    'description': NotRequired[str],
    'favorited_count': NotRequired[int],
    'id': NotRequired[str],
    'images': NotRequired[list[ModelFanaticscollectImages]],
    'inserted_at': NotRequired[str],
    'integer_id': NotRequired[int],
    'is_closed': NotRequired[bool],
    'is_fanatics_authentic': NotRequired[bool],
    'is_flash': NotRequired[bool],
    'listing_type': NotRequired[str],
    'lot_string': NotRequired[str],
    'marketplace_eye_appeal': NotRequired[str],
    'sale_history': NotRequired[list[ModelFanaticscollectSale]],
    'slug': NotRequired[str],
    'sold_date': NotRequired[str],
    'sold_for': NotRequired[ModelFanaticscollectMoney],
    'starting_price': NotRequired[ModelFanaticscollectMoney],
    'status': NotRequired[str],
    'subtitle': NotRequired[str],
    'title': NotRequired[str],
    'updated_at': NotRequired[str],
    'url': NotRequired[str],
    'vault_item': NotRequired[ModelFanaticscollectVaultItem],
}, total=False)

ModelFanaticscollectVaultItem = TypedDict('ModelFanaticscollectVaultItem', {
    'grading_service_url': NotRequired[str],
    'id': NotRequired[str],
    'integer_id': NotRequired[int],
    'origin_label': NotRequired[str],
    'origin_type': NotRequired[str],
    'safe_market_value': NotRequired[ModelFanaticscollectMoney],
    'similar_item_transactions': NotRequired[list[ModelFanaticscollectSale]],
    'suggested_asking_price': NotRequired[ModelFanaticscollectMoney],
    'video_url': NotRequired[str],
}, total=False)

ModelFanaticscollectSale = TypedDict('ModelFanaticscollectSale', {
    'sold_date': NotRequired[str],
    'sold_for': NotRequired[ModelFanaticscollectMoney],
}, total=False)

ModelFanaticscollectImages = TypedDict('ModelFanaticscollectImages', {
    'large': NotRequired[str],
    'medium': NotRequired[str],
    'small': NotRequired[str],
    'thumbnail': NotRequired[str],
}, total=False)

ModelFanaticscollectCardLadderEstimate = TypedDict('ModelFanaticscollectCardLadderEstimate', {
    'estimated_max': NotRequired[ModelFanaticscollectMoney],
    'estimated_min': NotRequired[ModelFanaticscollectMoney],
    'estimated_value': NotRequired[ModelFanaticscollectMoney],
}, total=False)

ModelFanaticscollectAuction = TypedDict('ModelFanaticscollectAuction', {
    'auction_integer_id': NotRequired[int],
    'ends_at': NotRequired[str],
    'id': NotRequired[str],
    'integer_id': NotRequired[int],
    'marketplace': NotRequired[str],
    'name': NotRequired[str],
    'payout_date': NotRequired[str],
    'short_name': NotRequired[str],
    'starts_at': NotRequired[str],
    'status': NotRequired[str],
    'timer': NotRequired[ModelFanaticscollectAuctionTimer],
    'type': NotRequired[str],
    'urn': NotRequired[str],
}, total=False)

ModelFanaticscollectAuctionTimer = TypedDict('ModelFanaticscollectAuctionTimer', {
    'auction_ends_at': NotRequired[str],
    'auction_starts_at': NotRequired[str],
    'window_duration_seconds': NotRequired[int],
    'window_ends_at': NotRequired[str],
    'window_ordinal': NotRequired[int],
}, total=False)

ModelFanaticscollectRecentlyRippedResponse = TypedDict('ModelFanaticscollectRecentlyRippedResponse', {
    'checklist_id': NotRequired[str],
    'items': NotRequired[list[ModelFanaticscollectRecentlyRip]],
}, total=False)

ModelFanaticscollectRecentlyRip = TypedDict('ModelFanaticscollectRecentlyRip', {
    'card_image_url': NotRequired[str],
    'card_title': NotRequired[str],
    'item_type': NotRequired[str],
    'pack_image_url': NotRequired[str],
    'pack_name': NotRequired[str],
    'revealed_at': NotRequired[str],
}, total=False)

ModelFanaticscollectInstantRipsPacksResponse = TypedDict('ModelFanaticscollectInstantRipsPacksResponse', {
    'category_id': NotRequired[str],
    'packs': NotRequired[list[ModelFanaticscollectInstantRipsPack]],
}, total=False)

ModelFanaticscollectInstantRipsPack = TypedDict('ModelFanaticscollectInstantRipsPack', {
    'badge': NotRequired[str],
    'cards_per_pack': NotRequired[int],
    'checklist_id': NotRequired[str],
    'image_url': NotRequired[str],
    'listing_id': NotRequired[str],
    'odds': NotRequired[list[ModelFanaticscollectInstantRipsOddsTier]],
    'price': NotRequired[ModelFanaticscollectMoney],
    'status': NotRequired[str],
    'tier': NotRequired[int],
    'title': NotRequired[str],
    'variant': NotRequired[str],
}, total=False)

ModelFanaticscollectInstantRipsOddsTier = TypedDict('ModelFanaticscollectInstantRipsOddsTier', {
    'count': NotRequired[int],
    'hit_rate_percentage': NotRequired[float],
    'type': NotRequired[str],
}, total=False)

ModelFanaticscollectPackChecklistResponse = TypedDict('ModelFanaticscollectPackChecklistResponse', {
    'cards': NotRequired[list[ModelFanaticscollectPackChecklistCard]],
    'checklist_id': NotRequired[str],
    'has_next': NotRequired[bool],
    'next_cursor': NotRequired[str],
    'tier': NotRequired[str],
}, total=False)

ModelFanaticscollectPackChecklistCard = TypedDict('ModelFanaticscollectPackChecklistCard', {
    'brand': NotRequired[str],
    'card_number': NotRequired[str],
    'grade': NotRequired[float],
    'grader': NotRequired[str],
    'id': NotRequired[str],
    'population': NotRequired[int],
    'set': NotRequired[str],
    'subject': NotRequired[str],
    'tier': NotRequired[str],
    'title': NotRequired[str],
    'year': NotRequired[str],
}, total=False)

ModelFanaticscollectInstantRipsPackCategoriesResponse = TypedDict('ModelFanaticscollectInstantRipsPackCategoriesResponse', {
    'categories': NotRequired[list[ModelFanaticscollectInstantRipsPackCategory]],
}, total=False)

ModelFanaticscollectInstantRipsPackCategory = TypedDict('ModelFanaticscollectInstantRipsPackCategory', {
    'default_listing_id': NotRequired[str],
    'id': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelFanaticscollectInstantRipsCategoriesResponseDoc = TypedDict('ModelFanaticscollectInstantRipsCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelFanaticscollectInstantRipsCategoriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelFanaticscollectInstantRipsCategoriesResponse = TypedDict('ModelFanaticscollectInstantRipsCategoriesResponse', {
    'categories': NotRequired[list[ModelFanaticscollectInstantRipsCategory]],
}, total=False)

ModelFanaticscollectInstantRipsCategory = TypedDict('ModelFanaticscollectInstantRipsCategory', {
    'id': NotRequired[str],
    'max_price': NotRequired[ModelFanaticscollectMoney],
    'min_price': NotRequired[ModelFanaticscollectMoney],
    'name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelFanaticscollectInstantPackReleasesResponse = TypedDict('ModelFanaticscollectInstantPackReleasesResponse', {
    'releases': NotRequired[list[ModelFanaticscollectInstantPackReleaseRef]],
}, total=False)

ModelFanaticscollectInstantPackReleaseRef = TypedDict('ModelFanaticscollectInstantPackReleaseRef', {
    'checklist_id': NotRequired[str],
    'id': NotRequired[str],
    'launch_at': NotRequired[str],
    'listing_id': NotRequired[str],
}, total=False)

ModelFanaticscollectInstantPackRelease = TypedDict('ModelFanaticscollectInstantPackRelease', {
    'cards_per_pack': NotRequired[int],
    'checklist_id': NotRequired[str],
    'checklist_url': NotRequired[str],
    'id': NotRequired[str],
    'launch_at': NotRequired[str],
    'listing_id': NotRequired[str],
    'odds': NotRequired[list[ModelFanaticscollectInstantPackTreatment]],
    'price_amount_in_cents': NotRequired[int],
    'released_at': NotRequired[str],
    'status': NotRequired[str],
    'subtitle': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelFanaticscollectInstantPackTreatment = TypedDict('ModelFanaticscollectInstantPackTreatment', {
    'cards_per_pack': NotRequired[float],
    'name': NotRequired[str],
    'odds_display': NotRequired[str],
    'reveal_order': NotRequired[int],
}, total=False)

ModelFanaticscollectCategoriesResponseDoc = TypedDict('ModelFanaticscollectCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelFanaticscollectCategories],
    'msg': NotRequired[str],
}, total=False)

ModelFanaticscollectCategories = TypedDict('ModelFanaticscollectCategories', {
    'category_parents': NotRequired[list[str]],
    'eye_appeal_grades': NotRequired[list[str]],
    'grading_services': NotRequired[list[str]],
    'marketplaces': NotRequired[list[str]],
    'sold_item_categories': NotRequired[list[str]],
    'sold_item_grading_services': NotRequired[list[str]],
    'sold_item_sort_options': NotRequired[list[ModelFanaticscollectSortOption]],
    'sort_options': NotRequired[list[ModelFanaticscollectSortOption]],
    'statuses': NotRequired[list[str]],
    'sub_categories': NotRequired[list[ModelFanaticscollectSubCategory]],
}, total=False)

ModelFanaticscollectSubCategory = TypedDict('ModelFanaticscollectSubCategory', {
    'category_parent': NotRequired[str],
    'name': NotRequired[str],
    'path': NotRequired[str],
}, total=False)

ModelFanaticscollectSortOption = TypedDict('ModelFanaticscollectSortOption', {
    'display_name': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelFanaticscollectAuctionsResponseDoc = TypedDict('ModelFanaticscollectAuctionsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelFanaticscollectAuctionsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelFanaticscollectAuctionsResponse = TypedDict('ModelFanaticscollectAuctionsResponse', {
    'auctions': NotRequired[list[ModelFanaticscollectAuction]],
}, total=False)

FanaticscollectAuctionsResponse = ModelFanaticscollectAuctionsResponseDoc
FanaticscollectAuctionsParams = TypedDict('FanaticscollectAuctionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

FanaticscollectCategoriesResponse = ModelFanaticscollectCategoriesResponseDoc
FanaticscollectCategoriesParams = TypedDict('FanaticscollectCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

FanaticscollectInstantPackReleaseResponse = Any
FanaticscollectInstantPackReleaseParams = TypedDict('FanaticscollectInstantPackReleaseParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'checklist_id': Required[str],
}, total=False)

FanaticscollectInstantPackReleasesResponse = Any
FanaticscollectInstantPackReleasesParams = TypedDict('FanaticscollectInstantPackReleasesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

FanaticscollectInstantRipsCategoriesResponse = ModelFanaticscollectInstantRipsCategoriesResponseDoc
FanaticscollectInstantRipsCategoriesParams = TypedDict('FanaticscollectInstantRipsCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

FanaticscollectInstantRipsPackCategoriesResponse = Any
FanaticscollectInstantRipsPackCategoriesParams = TypedDict('FanaticscollectInstantRipsPackCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

FanaticscollectInstantRipsPackChecklistResponse = Any
FanaticscollectInstantRipsPackChecklistParams = TypedDict('FanaticscollectInstantRipsPackChecklistParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'checklist_id': Required[str],
    'tier': NotRequired[Literal['BASE', 'CHASE', 'GRAIL']],
    'cursor': NotRequired[str],
}, total=False)

FanaticscollectInstantRipsPacksResponse = Any
FanaticscollectInstantRipsPacksParams = TypedDict('FanaticscollectInstantRipsPacksParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'category_id': Required[str],
}, total=False)

FanaticscollectRecentlyRippedResponse = Any
FanaticscollectRecentlyRippedParams = TypedDict('FanaticscollectRecentlyRippedParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'checklist_id': NotRequired[str],
}, total=False)

FanaticscollectListingResponse = ModelFanaticscollectListingResponseDoc
FanaticscollectListingParams = TypedDict('FanaticscollectListingParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'type': NotRequired[Literal['WEEKLY', 'PREMIER', 'FIXED']],
}, total=False)

FanaticscollectNewsroomResponse = Any
FanaticscollectNewsroomParams = TypedDict('FanaticscollectNewsroomParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'page': NotRequired[int],
    'category': NotRequired[str],
    'tags': NotRequired[str],
    'sort_by': NotRequired[Literal['newest', 'oldest']],
}, total=False)

FanaticscollectNewsroomFiltersResponse = Any
FanaticscollectNewsroomFiltersParams = TypedDict('FanaticscollectNewsroomFiltersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

FanaticscollectSearchResponse = ModelFanaticscollectSearchResponseDoc
FanaticscollectSearchParams = TypedDict('FanaticscollectSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
    'marketplace': NotRequired[Literal['WEEKLY', 'PREMIER', 'FIXED']],
    'category_parent': NotRequired[Literal['Sports Cards', 'Trading Card Games', 'Other', 'Video Games', 'Comics']],
    'sub_category': NotRequired[str],
    'grading_service': NotRequired[Literal['Ungraded', 'CGC', 'PSA', 'BGS', 'SGC', 'Other Approved', 'PSA/DNA', 'CSG', 'MBA', 'PSA_DNA', 'BVG', 'OTHER_APPROVED', 'BCCG', 'WATA', 'GAI', 'VGA', 'CBCS', 'UDA', 'CAC', 'KSA', 'PCGS']],
    'certified_seller': NotRequired[str],
    'seller_id': NotRequired[str],
    'brand': NotRequired[str],
    'auction_urn': NotRequired[str],
    'status': NotRequired[Literal['LIVE', 'SOLD', 'ALL']],
    'allow_offers': NotRequired[bool],
    'has_offers': NotRequired[bool],
    'great_price': NotRequired[bool],
    'min_price': NotRequired[float],
    'max_price': NotRequired[float],
    'min_year': NotRequired[int],
    'max_year': NotRequired[int],
    'min_grade': NotRequired[float],
    'max_grade': NotRequired[float],
    'sort': NotRequired[Literal['recommended', 'recently_added', 'best_deals', 'lot_number', 'lowest_price', 'highest_price', 'best_value', 'earliest_year', 'latest_year', 'earliest_sale_date', 'latest_sale_date']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

FanaticscollectSoldItemsResponse = ModelFanaticscollectSoldItemsResponseDoc
FanaticscollectSoldItemsParams = TypedDict('FanaticscollectSoldItemsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'title': NotRequired[str],
    'category': NotRequired[Literal['Trading Cards', 'Baseball', 'Basketball', 'Football', 'Hockey', 'Golf', 'Boxing & MMA', 'Soccer', 'Tennis', 'Racing', 'Misc Sports', 'Non-Sport', 'Yu-Gi-Oh!', 'Magic The Gathering', 'Pokémon', 'Collectible Card Games', 'Miscellaneous', 'Memorabilia', 'Photos', 'Comics', 'Tickets', 'Coins', 'Video Games']],
    'grading_service': NotRequired[Literal['PSA', 'SGC', 'BGS', 'BVG', 'BCCG', 'CGC', 'CSG', 'ungraded']],
    'eye_appeal_grade': NotRequired[Literal['Eye Appeal - A', 'Eye Appeal - E', 'Eye Appeal - S']],
    'min_year': NotRequired[int],
    'max_year': NotRequired[int],
    'min_price': NotRequired[float],
    'max_price': NotRequired[float],
    'sort': NotRequired[Literal['sold_date_desc', 'highest_price', 'lowest_price']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

FanaticscollectTrendingSearchesResponse = ModelFanaticscollectTrendingSearchesResponseDoc
FanaticscollectTrendingSearchesParams = TypedDict('FanaticscollectTrendingSearchesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'limit': NotRequired[int],
}, total=False)

class FanaticscollectGroup:
    @overload
    def auctions(self, **params: Unpack[FanaticscollectAuctionsStreamParams]) -> BinaryIO: ...
    @overload
    def auctions(self, **params: Unpack[FanaticscollectAuctionsTextResponseParams]) -> str: ...
    @overload
    def auctions(self, **params: Unpack[FanaticscollectAuctionsDefaultParams]) -> FanaticscollectAuctionsResponse: ...
    @overload
    def categories(self, **params: Unpack[FanaticscollectCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[FanaticscollectCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[FanaticscollectCategoriesDefaultParams]) -> FanaticscollectCategoriesResponse: ...
    @overload
    def instant_pack_release(self, **params: Unpack[FanaticscollectInstantPackReleaseStreamParams]) -> BinaryIO: ...
    @overload
    def instant_pack_release(self, **params: Unpack[FanaticscollectInstantPackReleaseTextResponseParams]) -> str: ...
    @overload
    def instant_pack_release(self, **params: Unpack[FanaticscollectInstantPackReleaseDefaultParams]) -> FanaticscollectInstantPackReleaseResponse: ...
    @overload
    def instant_pack_releases(self, **params: Unpack[FanaticscollectInstantPackReleasesStreamParams]) -> BinaryIO: ...
    @overload
    def instant_pack_releases(self, **params: Unpack[FanaticscollectInstantPackReleasesTextResponseParams]) -> str: ...
    @overload
    def instant_pack_releases(self, **params: Unpack[FanaticscollectInstantPackReleasesDefaultParams]) -> FanaticscollectInstantPackReleasesResponse: ...
    @overload
    def instant_rips_categories(self, **params: Unpack[FanaticscollectInstantRipsCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def instant_rips_categories(self, **params: Unpack[FanaticscollectInstantRipsCategoriesTextResponseParams]) -> str: ...
    @overload
    def instant_rips_categories(self, **params: Unpack[FanaticscollectInstantRipsCategoriesDefaultParams]) -> FanaticscollectInstantRipsCategoriesResponse: ...
    @overload
    def instant_rips_pack_categories(self, **params: Unpack[FanaticscollectInstantRipsPackCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def instant_rips_pack_categories(self, **params: Unpack[FanaticscollectInstantRipsPackCategoriesTextResponseParams]) -> str: ...
    @overload
    def instant_rips_pack_categories(self, **params: Unpack[FanaticscollectInstantRipsPackCategoriesDefaultParams]) -> FanaticscollectInstantRipsPackCategoriesResponse: ...
    @overload
    def instant_rips_pack_checklist(self, **params: Unpack[FanaticscollectInstantRipsPackChecklistStreamParams]) -> BinaryIO: ...
    @overload
    def instant_rips_pack_checklist(self, **params: Unpack[FanaticscollectInstantRipsPackChecklistTextResponseParams]) -> str: ...
    @overload
    def instant_rips_pack_checklist(self, **params: Unpack[FanaticscollectInstantRipsPackChecklistDefaultParams]) -> FanaticscollectInstantRipsPackChecklistResponse: ...
    @overload
    def instant_rips_packs(self, **params: Unpack[FanaticscollectInstantRipsPacksStreamParams]) -> BinaryIO: ...
    @overload
    def instant_rips_packs(self, **params: Unpack[FanaticscollectInstantRipsPacksTextResponseParams]) -> str: ...
    @overload
    def instant_rips_packs(self, **params: Unpack[FanaticscollectInstantRipsPacksDefaultParams]) -> FanaticscollectInstantRipsPacksResponse: ...
    @overload
    def recently_ripped(self, **params: Unpack[FanaticscollectRecentlyRippedStreamParams]) -> BinaryIO: ...
    @overload
    def recently_ripped(self, **params: Unpack[FanaticscollectRecentlyRippedTextResponseParams]) -> str: ...
    @overload
    def recently_ripped(self, **params: Unpack[FanaticscollectRecentlyRippedDefaultParams]) -> FanaticscollectRecentlyRippedResponse: ...
    @overload
    def listing(self, **params: Unpack[FanaticscollectListingStreamParams]) -> BinaryIO: ...
    @overload
    def listing(self, **params: Unpack[FanaticscollectListingTextResponseParams]) -> str: ...
    @overload
    def listing(self, **params: Unpack[FanaticscollectListingDefaultParams]) -> FanaticscollectListingResponse: ...
    @overload
    def newsroom(self, **params: Unpack[FanaticscollectNewsroomStreamParams]) -> BinaryIO: ...
    @overload
    def newsroom(self, **params: Unpack[FanaticscollectNewsroomTextResponseParams]) -> str: ...
    @overload
    def newsroom(self, **params: Unpack[FanaticscollectNewsroomDefaultParams]) -> FanaticscollectNewsroomResponse: ...
    @overload
    def newsroom_filters(self, **params: Unpack[FanaticscollectNewsroomFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def newsroom_filters(self, **params: Unpack[FanaticscollectNewsroomFiltersTextResponseParams]) -> str: ...
    @overload
    def newsroom_filters(self, **params: Unpack[FanaticscollectNewsroomFiltersDefaultParams]) -> FanaticscollectNewsroomFiltersResponse: ...
    @overload
    def search(self, **params: Unpack[FanaticscollectSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[FanaticscollectSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[FanaticscollectSearchDefaultParams]) -> FanaticscollectSearchResponse: ...
    @overload
    def sold_items(self, **params: Unpack[FanaticscollectSoldItemsStreamParams]) -> BinaryIO: ...
    @overload
    def sold_items(self, **params: Unpack[FanaticscollectSoldItemsTextResponseParams]) -> str: ...
    @overload
    def sold_items(self, **params: Unpack[FanaticscollectSoldItemsDefaultParams]) -> FanaticscollectSoldItemsResponse: ...
    @overload
    def trending_searches(self, **params: Unpack[FanaticscollectTrendingSearchesStreamParams]) -> BinaryIO: ...
    @overload
    def trending_searches(self, **params: Unpack[FanaticscollectTrendingSearchesTextResponseParams]) -> str: ...
    @overload
    def trending_searches(self, **params: Unpack[FanaticscollectTrendingSearchesDefaultParams]) -> FanaticscollectTrendingSearchesResponse: ...

OperationId = Literal[
    'fanaticscollect-auctions',
    'fanaticscollect-categories',
    'fanaticscollect-instant-pack-release',
    'fanaticscollect-instant-pack-releases',
    'fanaticscollect-instant-rips-categories',
    'fanaticscollect-instant-rips-pack-categories',
    'fanaticscollect-instant-rips-pack-checklist',
    'fanaticscollect-instant-rips-packs',
    'fanaticscollect-recently-ripped',
    'fanaticscollect-listing',
    'fanaticscollect-newsroom',
    'fanaticscollect-newsroom-filters',
    'fanaticscollect-search',
    'fanaticscollect-sold-items',
    'fanaticscollect-trending-searches',
]

class CrawloraClient:
    fanaticscollect: FanaticscollectGroup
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
        operation_id: Literal['fanaticscollect-auctions'],
        params: FanaticscollectAuctionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FanaticscollectAuctionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['fanaticscollect-categories'],
        params: FanaticscollectCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FanaticscollectCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['fanaticscollect-instant-pack-release'],
        params: FanaticscollectInstantPackReleaseParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FanaticscollectInstantPackReleaseResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['fanaticscollect-instant-pack-releases'],
        params: FanaticscollectInstantPackReleasesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FanaticscollectInstantPackReleasesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['fanaticscollect-instant-rips-categories'],
        params: FanaticscollectInstantRipsCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FanaticscollectInstantRipsCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['fanaticscollect-instant-rips-pack-categories'],
        params: FanaticscollectInstantRipsPackCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FanaticscollectInstantRipsPackCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['fanaticscollect-instant-rips-pack-checklist'],
        params: FanaticscollectInstantRipsPackChecklistParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FanaticscollectInstantRipsPackChecklistResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['fanaticscollect-instant-rips-packs'],
        params: FanaticscollectInstantRipsPacksParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FanaticscollectInstantRipsPacksResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['fanaticscollect-recently-ripped'],
        params: FanaticscollectRecentlyRippedParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FanaticscollectRecentlyRippedResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['fanaticscollect-listing'],
        params: FanaticscollectListingParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FanaticscollectListingResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['fanaticscollect-newsroom'],
        params: FanaticscollectNewsroomParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FanaticscollectNewsroomResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['fanaticscollect-newsroom-filters'],
        params: FanaticscollectNewsroomFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FanaticscollectNewsroomFiltersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['fanaticscollect-search'],
        params: FanaticscollectSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FanaticscollectSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['fanaticscollect-sold-items'],
        params: FanaticscollectSoldItemsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FanaticscollectSoldItemsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['fanaticscollect-trending-searches'],
        params: FanaticscollectTrendingSearchesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FanaticscollectTrendingSearchesResponse: ...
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
        operation_id: Literal['fanaticscollect-auctions'],
        params: FanaticscollectAuctionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FanaticscollectAuctionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['fanaticscollect-categories'],
        params: FanaticscollectCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FanaticscollectCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['fanaticscollect-instant-pack-release'],
        params: FanaticscollectInstantPackReleaseParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FanaticscollectInstantPackReleaseResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['fanaticscollect-instant-pack-releases'],
        params: FanaticscollectInstantPackReleasesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FanaticscollectInstantPackReleasesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['fanaticscollect-instant-rips-categories'],
        params: FanaticscollectInstantRipsCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FanaticscollectInstantRipsCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['fanaticscollect-instant-rips-pack-categories'],
        params: FanaticscollectInstantRipsPackCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FanaticscollectInstantRipsPackCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['fanaticscollect-instant-rips-pack-checklist'],
        params: FanaticscollectInstantRipsPackChecklistParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FanaticscollectInstantRipsPackChecklistResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['fanaticscollect-instant-rips-packs'],
        params: FanaticscollectInstantRipsPacksParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FanaticscollectInstantRipsPacksResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['fanaticscollect-recently-ripped'],
        params: FanaticscollectRecentlyRippedParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FanaticscollectRecentlyRippedResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['fanaticscollect-listing'],
        params: FanaticscollectListingParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FanaticscollectListingResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['fanaticscollect-newsroom'],
        params: FanaticscollectNewsroomParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FanaticscollectNewsroomResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['fanaticscollect-newsroom-filters'],
        params: FanaticscollectNewsroomFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FanaticscollectNewsroomFiltersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['fanaticscollect-search'],
        params: FanaticscollectSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FanaticscollectSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['fanaticscollect-sold-items'],
        params: FanaticscollectSoldItemsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FanaticscollectSoldItemsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['fanaticscollect-trending-searches'],
        params: FanaticscollectTrendingSearchesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FanaticscollectTrendingSearchesResponse: ...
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

class FanaticsCollectClient(CrawloraClient):
    def __enter__(self) -> FanaticsCollectClient: ...
    @overload
    def auctions(self, **params: Unpack[FanaticscollectAuctionsStreamParams]) -> BinaryIO: ...
    @overload
    def auctions(self, **params: Unpack[FanaticscollectAuctionsTextResponseParams]) -> str: ...
    @overload
    def auctions(self, **params: Unpack[FanaticscollectAuctionsDefaultParams]) -> FanaticscollectAuctionsResponse: ...
    @overload
    def categories(self, **params: Unpack[FanaticscollectCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[FanaticscollectCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[FanaticscollectCategoriesDefaultParams]) -> FanaticscollectCategoriesResponse: ...
    @overload
    def instant_pack_release(self, **params: Unpack[FanaticscollectInstantPackReleaseStreamParams]) -> BinaryIO: ...
    @overload
    def instant_pack_release(self, **params: Unpack[FanaticscollectInstantPackReleaseTextResponseParams]) -> str: ...
    @overload
    def instant_pack_release(self, **params: Unpack[FanaticscollectInstantPackReleaseDefaultParams]) -> FanaticscollectInstantPackReleaseResponse: ...
    @overload
    def instant_pack_releases(self, **params: Unpack[FanaticscollectInstantPackReleasesStreamParams]) -> BinaryIO: ...
    @overload
    def instant_pack_releases(self, **params: Unpack[FanaticscollectInstantPackReleasesTextResponseParams]) -> str: ...
    @overload
    def instant_pack_releases(self, **params: Unpack[FanaticscollectInstantPackReleasesDefaultParams]) -> FanaticscollectInstantPackReleasesResponse: ...
    @overload
    def instant_rips_categories(self, **params: Unpack[FanaticscollectInstantRipsCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def instant_rips_categories(self, **params: Unpack[FanaticscollectInstantRipsCategoriesTextResponseParams]) -> str: ...
    @overload
    def instant_rips_categories(self, **params: Unpack[FanaticscollectInstantRipsCategoriesDefaultParams]) -> FanaticscollectInstantRipsCategoriesResponse: ...
    @overload
    def instant_rips_pack_categories(self, **params: Unpack[FanaticscollectInstantRipsPackCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def instant_rips_pack_categories(self, **params: Unpack[FanaticscollectInstantRipsPackCategoriesTextResponseParams]) -> str: ...
    @overload
    def instant_rips_pack_categories(self, **params: Unpack[FanaticscollectInstantRipsPackCategoriesDefaultParams]) -> FanaticscollectInstantRipsPackCategoriesResponse: ...
    @overload
    def instant_rips_pack_checklist(self, **params: Unpack[FanaticscollectInstantRipsPackChecklistStreamParams]) -> BinaryIO: ...
    @overload
    def instant_rips_pack_checklist(self, **params: Unpack[FanaticscollectInstantRipsPackChecklistTextResponseParams]) -> str: ...
    @overload
    def instant_rips_pack_checklist(self, **params: Unpack[FanaticscollectInstantRipsPackChecklistDefaultParams]) -> FanaticscollectInstantRipsPackChecklistResponse: ...
    @overload
    def instant_rips_packs(self, **params: Unpack[FanaticscollectInstantRipsPacksStreamParams]) -> BinaryIO: ...
    @overload
    def instant_rips_packs(self, **params: Unpack[FanaticscollectInstantRipsPacksTextResponseParams]) -> str: ...
    @overload
    def instant_rips_packs(self, **params: Unpack[FanaticscollectInstantRipsPacksDefaultParams]) -> FanaticscollectInstantRipsPacksResponse: ...
    @overload
    def recently_ripped(self, **params: Unpack[FanaticscollectRecentlyRippedStreamParams]) -> BinaryIO: ...
    @overload
    def recently_ripped(self, **params: Unpack[FanaticscollectRecentlyRippedTextResponseParams]) -> str: ...
    @overload
    def recently_ripped(self, **params: Unpack[FanaticscollectRecentlyRippedDefaultParams]) -> FanaticscollectRecentlyRippedResponse: ...
    @overload
    def listing(self, **params: Unpack[FanaticscollectListingStreamParams]) -> BinaryIO: ...
    @overload
    def listing(self, **params: Unpack[FanaticscollectListingTextResponseParams]) -> str: ...
    @overload
    def listing(self, **params: Unpack[FanaticscollectListingDefaultParams]) -> FanaticscollectListingResponse: ...
    @overload
    def newsroom(self, **params: Unpack[FanaticscollectNewsroomStreamParams]) -> BinaryIO: ...
    @overload
    def newsroom(self, **params: Unpack[FanaticscollectNewsroomTextResponseParams]) -> str: ...
    @overload
    def newsroom(self, **params: Unpack[FanaticscollectNewsroomDefaultParams]) -> FanaticscollectNewsroomResponse: ...
    @overload
    def newsroom_filters(self, **params: Unpack[FanaticscollectNewsroomFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def newsroom_filters(self, **params: Unpack[FanaticscollectNewsroomFiltersTextResponseParams]) -> str: ...
    @overload
    def newsroom_filters(self, **params: Unpack[FanaticscollectNewsroomFiltersDefaultParams]) -> FanaticscollectNewsroomFiltersResponse: ...
    @overload
    def search(self, **params: Unpack[FanaticscollectSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[FanaticscollectSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[FanaticscollectSearchDefaultParams]) -> FanaticscollectSearchResponse: ...
    @overload
    def sold_items(self, **params: Unpack[FanaticscollectSoldItemsStreamParams]) -> BinaryIO: ...
    @overload
    def sold_items(self, **params: Unpack[FanaticscollectSoldItemsTextResponseParams]) -> str: ...
    @overload
    def sold_items(self, **params: Unpack[FanaticscollectSoldItemsDefaultParams]) -> FanaticscollectSoldItemsResponse: ...
    @overload
    def trending_searches(self, **params: Unpack[FanaticscollectTrendingSearchesStreamParams]) -> BinaryIO: ...
    @overload
    def trending_searches(self, **params: Unpack[FanaticscollectTrendingSearchesTextResponseParams]) -> str: ...
    @overload
    def trending_searches(self, **params: Unpack[FanaticscollectTrendingSearchesDefaultParams]) -> FanaticscollectTrendingSearchesResponse: ...

class AsyncFanaticsCollectClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncFanaticsCollectClient: ...
    fanaticscollect: _AsyncFanaticscollectGroup
    @overload
    async def auctions(self, **params: Unpack[FanaticscollectAuctionsStreamParams]) -> BinaryIO: ...
    @overload
    async def auctions(self, **params: Unpack[FanaticscollectAuctionsTextResponseParams]) -> str: ...
    @overload
    async def auctions(self, **params: Unpack[FanaticscollectAuctionsDefaultParams]) -> FanaticscollectAuctionsResponse: ...
    @overload
    async def categories(self, **params: Unpack[FanaticscollectCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[FanaticscollectCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[FanaticscollectCategoriesDefaultParams]) -> FanaticscollectCategoriesResponse: ...
    @overload
    async def instant_pack_release(self, **params: Unpack[FanaticscollectInstantPackReleaseStreamParams]) -> BinaryIO: ...
    @overload
    async def instant_pack_release(self, **params: Unpack[FanaticscollectInstantPackReleaseTextResponseParams]) -> str: ...
    @overload
    async def instant_pack_release(self, **params: Unpack[FanaticscollectInstantPackReleaseDefaultParams]) -> FanaticscollectInstantPackReleaseResponse: ...
    @overload
    async def instant_pack_releases(self, **params: Unpack[FanaticscollectInstantPackReleasesStreamParams]) -> BinaryIO: ...
    @overload
    async def instant_pack_releases(self, **params: Unpack[FanaticscollectInstantPackReleasesTextResponseParams]) -> str: ...
    @overload
    async def instant_pack_releases(self, **params: Unpack[FanaticscollectInstantPackReleasesDefaultParams]) -> FanaticscollectInstantPackReleasesResponse: ...
    @overload
    async def instant_rips_categories(self, **params: Unpack[FanaticscollectInstantRipsCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def instant_rips_categories(self, **params: Unpack[FanaticscollectInstantRipsCategoriesTextResponseParams]) -> str: ...
    @overload
    async def instant_rips_categories(self, **params: Unpack[FanaticscollectInstantRipsCategoriesDefaultParams]) -> FanaticscollectInstantRipsCategoriesResponse: ...
    @overload
    async def instant_rips_pack_categories(self, **params: Unpack[FanaticscollectInstantRipsPackCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def instant_rips_pack_categories(self, **params: Unpack[FanaticscollectInstantRipsPackCategoriesTextResponseParams]) -> str: ...
    @overload
    async def instant_rips_pack_categories(self, **params: Unpack[FanaticscollectInstantRipsPackCategoriesDefaultParams]) -> FanaticscollectInstantRipsPackCategoriesResponse: ...
    @overload
    async def instant_rips_pack_checklist(self, **params: Unpack[FanaticscollectInstantRipsPackChecklistStreamParams]) -> BinaryIO: ...
    @overload
    async def instant_rips_pack_checklist(self, **params: Unpack[FanaticscollectInstantRipsPackChecklistTextResponseParams]) -> str: ...
    @overload
    async def instant_rips_pack_checklist(self, **params: Unpack[FanaticscollectInstantRipsPackChecklistDefaultParams]) -> FanaticscollectInstantRipsPackChecklistResponse: ...
    @overload
    async def instant_rips_packs(self, **params: Unpack[FanaticscollectInstantRipsPacksStreamParams]) -> BinaryIO: ...
    @overload
    async def instant_rips_packs(self, **params: Unpack[FanaticscollectInstantRipsPacksTextResponseParams]) -> str: ...
    @overload
    async def instant_rips_packs(self, **params: Unpack[FanaticscollectInstantRipsPacksDefaultParams]) -> FanaticscollectInstantRipsPacksResponse: ...
    @overload
    async def recently_ripped(self, **params: Unpack[FanaticscollectRecentlyRippedStreamParams]) -> BinaryIO: ...
    @overload
    async def recently_ripped(self, **params: Unpack[FanaticscollectRecentlyRippedTextResponseParams]) -> str: ...
    @overload
    async def recently_ripped(self, **params: Unpack[FanaticscollectRecentlyRippedDefaultParams]) -> FanaticscollectRecentlyRippedResponse: ...
    @overload
    async def listing(self, **params: Unpack[FanaticscollectListingStreamParams]) -> BinaryIO: ...
    @overload
    async def listing(self, **params: Unpack[FanaticscollectListingTextResponseParams]) -> str: ...
    @overload
    async def listing(self, **params: Unpack[FanaticscollectListingDefaultParams]) -> FanaticscollectListingResponse: ...
    @overload
    async def newsroom(self, **params: Unpack[FanaticscollectNewsroomStreamParams]) -> BinaryIO: ...
    @overload
    async def newsroom(self, **params: Unpack[FanaticscollectNewsroomTextResponseParams]) -> str: ...
    @overload
    async def newsroom(self, **params: Unpack[FanaticscollectNewsroomDefaultParams]) -> FanaticscollectNewsroomResponse: ...
    @overload
    async def newsroom_filters(self, **params: Unpack[FanaticscollectNewsroomFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def newsroom_filters(self, **params: Unpack[FanaticscollectNewsroomFiltersTextResponseParams]) -> str: ...
    @overload
    async def newsroom_filters(self, **params: Unpack[FanaticscollectNewsroomFiltersDefaultParams]) -> FanaticscollectNewsroomFiltersResponse: ...
    @overload
    async def search(self, **params: Unpack[FanaticscollectSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[FanaticscollectSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[FanaticscollectSearchDefaultParams]) -> FanaticscollectSearchResponse: ...
    @overload
    async def sold_items(self, **params: Unpack[FanaticscollectSoldItemsStreamParams]) -> BinaryIO: ...
    @overload
    async def sold_items(self, **params: Unpack[FanaticscollectSoldItemsTextResponseParams]) -> str: ...
    @overload
    async def sold_items(self, **params: Unpack[FanaticscollectSoldItemsDefaultParams]) -> FanaticscollectSoldItemsResponse: ...
    @overload
    async def trending_searches(self, **params: Unpack[FanaticscollectTrendingSearchesStreamParams]) -> BinaryIO: ...
    @overload
    async def trending_searches(self, **params: Unpack[FanaticscollectTrendingSearchesTextResponseParams]) -> str: ...
    @overload
    async def trending_searches(self, **params: Unpack[FanaticscollectTrendingSearchesDefaultParams]) -> FanaticscollectTrendingSearchesResponse: ...

class _AsyncFanaticscollectGroup:
    @overload
    async def auctions(self, **params: Unpack[FanaticscollectAuctionsStreamParams]) -> BinaryIO: ...
    @overload
    async def auctions(self, **params: Unpack[FanaticscollectAuctionsTextResponseParams]) -> str: ...
    @overload
    async def auctions(self, **params: Unpack[FanaticscollectAuctionsDefaultParams]) -> FanaticscollectAuctionsResponse: ...
    @overload
    async def categories(self, **params: Unpack[FanaticscollectCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[FanaticscollectCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[FanaticscollectCategoriesDefaultParams]) -> FanaticscollectCategoriesResponse: ...
    @overload
    async def instant_pack_release(self, **params: Unpack[FanaticscollectInstantPackReleaseStreamParams]) -> BinaryIO: ...
    @overload
    async def instant_pack_release(self, **params: Unpack[FanaticscollectInstantPackReleaseTextResponseParams]) -> str: ...
    @overload
    async def instant_pack_release(self, **params: Unpack[FanaticscollectInstantPackReleaseDefaultParams]) -> FanaticscollectInstantPackReleaseResponse: ...
    @overload
    async def instant_pack_releases(self, **params: Unpack[FanaticscollectInstantPackReleasesStreamParams]) -> BinaryIO: ...
    @overload
    async def instant_pack_releases(self, **params: Unpack[FanaticscollectInstantPackReleasesTextResponseParams]) -> str: ...
    @overload
    async def instant_pack_releases(self, **params: Unpack[FanaticscollectInstantPackReleasesDefaultParams]) -> FanaticscollectInstantPackReleasesResponse: ...
    @overload
    async def instant_rips_categories(self, **params: Unpack[FanaticscollectInstantRipsCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def instant_rips_categories(self, **params: Unpack[FanaticscollectInstantRipsCategoriesTextResponseParams]) -> str: ...
    @overload
    async def instant_rips_categories(self, **params: Unpack[FanaticscollectInstantRipsCategoriesDefaultParams]) -> FanaticscollectInstantRipsCategoriesResponse: ...
    @overload
    async def instant_rips_pack_categories(self, **params: Unpack[FanaticscollectInstantRipsPackCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def instant_rips_pack_categories(self, **params: Unpack[FanaticscollectInstantRipsPackCategoriesTextResponseParams]) -> str: ...
    @overload
    async def instant_rips_pack_categories(self, **params: Unpack[FanaticscollectInstantRipsPackCategoriesDefaultParams]) -> FanaticscollectInstantRipsPackCategoriesResponse: ...
    @overload
    async def instant_rips_pack_checklist(self, **params: Unpack[FanaticscollectInstantRipsPackChecklistStreamParams]) -> BinaryIO: ...
    @overload
    async def instant_rips_pack_checklist(self, **params: Unpack[FanaticscollectInstantRipsPackChecklistTextResponseParams]) -> str: ...
    @overload
    async def instant_rips_pack_checklist(self, **params: Unpack[FanaticscollectInstantRipsPackChecklistDefaultParams]) -> FanaticscollectInstantRipsPackChecklistResponse: ...
    @overload
    async def instant_rips_packs(self, **params: Unpack[FanaticscollectInstantRipsPacksStreamParams]) -> BinaryIO: ...
    @overload
    async def instant_rips_packs(self, **params: Unpack[FanaticscollectInstantRipsPacksTextResponseParams]) -> str: ...
    @overload
    async def instant_rips_packs(self, **params: Unpack[FanaticscollectInstantRipsPacksDefaultParams]) -> FanaticscollectInstantRipsPacksResponse: ...
    @overload
    async def recently_ripped(self, **params: Unpack[FanaticscollectRecentlyRippedStreamParams]) -> BinaryIO: ...
    @overload
    async def recently_ripped(self, **params: Unpack[FanaticscollectRecentlyRippedTextResponseParams]) -> str: ...
    @overload
    async def recently_ripped(self, **params: Unpack[FanaticscollectRecentlyRippedDefaultParams]) -> FanaticscollectRecentlyRippedResponse: ...
    @overload
    async def listing(self, **params: Unpack[FanaticscollectListingStreamParams]) -> BinaryIO: ...
    @overload
    async def listing(self, **params: Unpack[FanaticscollectListingTextResponseParams]) -> str: ...
    @overload
    async def listing(self, **params: Unpack[FanaticscollectListingDefaultParams]) -> FanaticscollectListingResponse: ...
    @overload
    async def newsroom(self, **params: Unpack[FanaticscollectNewsroomStreamParams]) -> BinaryIO: ...
    @overload
    async def newsroom(self, **params: Unpack[FanaticscollectNewsroomTextResponseParams]) -> str: ...
    @overload
    async def newsroom(self, **params: Unpack[FanaticscollectNewsroomDefaultParams]) -> FanaticscollectNewsroomResponse: ...
    @overload
    async def newsroom_filters(self, **params: Unpack[FanaticscollectNewsroomFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def newsroom_filters(self, **params: Unpack[FanaticscollectNewsroomFiltersTextResponseParams]) -> str: ...
    @overload
    async def newsroom_filters(self, **params: Unpack[FanaticscollectNewsroomFiltersDefaultParams]) -> FanaticscollectNewsroomFiltersResponse: ...
    @overload
    async def search(self, **params: Unpack[FanaticscollectSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[FanaticscollectSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[FanaticscollectSearchDefaultParams]) -> FanaticscollectSearchResponse: ...
    @overload
    async def sold_items(self, **params: Unpack[FanaticscollectSoldItemsStreamParams]) -> BinaryIO: ...
    @overload
    async def sold_items(self, **params: Unpack[FanaticscollectSoldItemsTextResponseParams]) -> str: ...
    @overload
    async def sold_items(self, **params: Unpack[FanaticscollectSoldItemsDefaultParams]) -> FanaticscollectSoldItemsResponse: ...
    @overload
    async def trending_searches(self, **params: Unpack[FanaticscollectTrendingSearchesStreamParams]) -> BinaryIO: ...
    @overload
    async def trending_searches(self, **params: Unpack[FanaticscollectTrendingSearchesTextResponseParams]) -> str: ...
    @overload
    async def trending_searches(self, **params: Unpack[FanaticscollectTrendingSearchesDefaultParams]) -> FanaticscollectTrendingSearchesResponse: ...

FanaticscollectAuctionsDefaultParams = TypedDict('FanaticscollectAuctionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

FanaticscollectAuctionsTextResponseParams = TypedDict('FanaticscollectAuctionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

FanaticscollectAuctionsStreamParams = TypedDict('FanaticscollectAuctionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

FanaticscollectCategoriesDefaultParams = TypedDict('FanaticscollectCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

FanaticscollectCategoriesTextResponseParams = TypedDict('FanaticscollectCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

FanaticscollectCategoriesStreamParams = TypedDict('FanaticscollectCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

FanaticscollectInstantPackReleaseDefaultParams = TypedDict('FanaticscollectInstantPackReleaseDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'checklist_id': Required[str],
}, total=False)

FanaticscollectInstantPackReleaseTextResponseParams = TypedDict('FanaticscollectInstantPackReleaseTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'checklist_id': Required[str],
}, total=False)

FanaticscollectInstantPackReleaseStreamParams = TypedDict('FanaticscollectInstantPackReleaseStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'checklist_id': Required[str],
}, total=False)

FanaticscollectInstantPackReleasesDefaultParams = TypedDict('FanaticscollectInstantPackReleasesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

FanaticscollectInstantPackReleasesTextResponseParams = TypedDict('FanaticscollectInstantPackReleasesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

FanaticscollectInstantPackReleasesStreamParams = TypedDict('FanaticscollectInstantPackReleasesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

FanaticscollectInstantRipsCategoriesDefaultParams = TypedDict('FanaticscollectInstantRipsCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

FanaticscollectInstantRipsCategoriesTextResponseParams = TypedDict('FanaticscollectInstantRipsCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

FanaticscollectInstantRipsCategoriesStreamParams = TypedDict('FanaticscollectInstantRipsCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

FanaticscollectInstantRipsPackCategoriesDefaultParams = TypedDict('FanaticscollectInstantRipsPackCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

FanaticscollectInstantRipsPackCategoriesTextResponseParams = TypedDict('FanaticscollectInstantRipsPackCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

FanaticscollectInstantRipsPackCategoriesStreamParams = TypedDict('FanaticscollectInstantRipsPackCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

FanaticscollectInstantRipsPackChecklistDefaultParams = TypedDict('FanaticscollectInstantRipsPackChecklistDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'checklist_id': Required[str],
    'tier': NotRequired[Literal['BASE', 'CHASE', 'GRAIL']],
    'cursor': NotRequired[str],
}, total=False)

FanaticscollectInstantRipsPackChecklistTextResponseParams = TypedDict('FanaticscollectInstantRipsPackChecklistTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'checklist_id': Required[str],
    'tier': NotRequired[Literal['BASE', 'CHASE', 'GRAIL']],
    'cursor': NotRequired[str],
}, total=False)

FanaticscollectInstantRipsPackChecklistStreamParams = TypedDict('FanaticscollectInstantRipsPackChecklistStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'checklist_id': Required[str],
    'tier': NotRequired[Literal['BASE', 'CHASE', 'GRAIL']],
    'cursor': NotRequired[str],
}, total=False)

FanaticscollectInstantRipsPacksDefaultParams = TypedDict('FanaticscollectInstantRipsPacksDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'category_id': Required[str],
}, total=False)

FanaticscollectInstantRipsPacksTextResponseParams = TypedDict('FanaticscollectInstantRipsPacksTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'category_id': Required[str],
}, total=False)

FanaticscollectInstantRipsPacksStreamParams = TypedDict('FanaticscollectInstantRipsPacksStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'category_id': Required[str],
}, total=False)

FanaticscollectRecentlyRippedDefaultParams = TypedDict('FanaticscollectRecentlyRippedDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'checklist_id': NotRequired[str],
}, total=False)

FanaticscollectRecentlyRippedTextResponseParams = TypedDict('FanaticscollectRecentlyRippedTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'checklist_id': NotRequired[str],
}, total=False)

FanaticscollectRecentlyRippedStreamParams = TypedDict('FanaticscollectRecentlyRippedStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'checklist_id': NotRequired[str],
}, total=False)

FanaticscollectListingDefaultParams = TypedDict('FanaticscollectListingDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'type': NotRequired[Literal['WEEKLY', 'PREMIER', 'FIXED']],
}, total=False)

FanaticscollectListingTextResponseParams = TypedDict('FanaticscollectListingTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'type': NotRequired[Literal['WEEKLY', 'PREMIER', 'FIXED']],
}, total=False)

FanaticscollectListingStreamParams = TypedDict('FanaticscollectListingStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'type': NotRequired[Literal['WEEKLY', 'PREMIER', 'FIXED']],
}, total=False)

FanaticscollectNewsroomDefaultParams = TypedDict('FanaticscollectNewsroomDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'page': NotRequired[int],
    'category': NotRequired[str],
    'tags': NotRequired[str],
    'sort_by': NotRequired[Literal['newest', 'oldest']],
}, total=False)

FanaticscollectNewsroomTextResponseParams = TypedDict('FanaticscollectNewsroomTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'page': NotRequired[int],
    'category': NotRequired[str],
    'tags': NotRequired[str],
    'sort_by': NotRequired[Literal['newest', 'oldest']],
}, total=False)

FanaticscollectNewsroomStreamParams = TypedDict('FanaticscollectNewsroomStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'page': NotRequired[int],
    'category': NotRequired[str],
    'tags': NotRequired[str],
    'sort_by': NotRequired[Literal['newest', 'oldest']],
}, total=False)

FanaticscollectNewsroomFiltersDefaultParams = TypedDict('FanaticscollectNewsroomFiltersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

FanaticscollectNewsroomFiltersTextResponseParams = TypedDict('FanaticscollectNewsroomFiltersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

FanaticscollectNewsroomFiltersStreamParams = TypedDict('FanaticscollectNewsroomFiltersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

FanaticscollectSearchDefaultParams = TypedDict('FanaticscollectSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
    'marketplace': NotRequired[Literal['WEEKLY', 'PREMIER', 'FIXED']],
    'category_parent': NotRequired[Literal['Sports Cards', 'Trading Card Games', 'Other', 'Video Games', 'Comics']],
    'sub_category': NotRequired[str],
    'grading_service': NotRequired[Literal['Ungraded', 'CGC', 'PSA', 'BGS', 'SGC', 'Other Approved', 'PSA/DNA', 'CSG', 'MBA', 'PSA_DNA', 'BVG', 'OTHER_APPROVED', 'BCCG', 'WATA', 'GAI', 'VGA', 'CBCS', 'UDA', 'CAC', 'KSA', 'PCGS']],
    'certified_seller': NotRequired[str],
    'seller_id': NotRequired[str],
    'brand': NotRequired[str],
    'auction_urn': NotRequired[str],
    'status': NotRequired[Literal['LIVE', 'SOLD', 'ALL']],
    'allow_offers': NotRequired[bool],
    'has_offers': NotRequired[bool],
    'great_price': NotRequired[bool],
    'min_price': NotRequired[float],
    'max_price': NotRequired[float],
    'min_year': NotRequired[int],
    'max_year': NotRequired[int],
    'min_grade': NotRequired[float],
    'max_grade': NotRequired[float],
    'sort': NotRequired[Literal['recommended', 'recently_added', 'best_deals', 'lot_number', 'lowest_price', 'highest_price', 'best_value', 'earliest_year', 'latest_year', 'earliest_sale_date', 'latest_sale_date']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

FanaticscollectSearchTextResponseParams = TypedDict('FanaticscollectSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
    'marketplace': NotRequired[Literal['WEEKLY', 'PREMIER', 'FIXED']],
    'category_parent': NotRequired[Literal['Sports Cards', 'Trading Card Games', 'Other', 'Video Games', 'Comics']],
    'sub_category': NotRequired[str],
    'grading_service': NotRequired[Literal['Ungraded', 'CGC', 'PSA', 'BGS', 'SGC', 'Other Approved', 'PSA/DNA', 'CSG', 'MBA', 'PSA_DNA', 'BVG', 'OTHER_APPROVED', 'BCCG', 'WATA', 'GAI', 'VGA', 'CBCS', 'UDA', 'CAC', 'KSA', 'PCGS']],
    'certified_seller': NotRequired[str],
    'seller_id': NotRequired[str],
    'brand': NotRequired[str],
    'auction_urn': NotRequired[str],
    'status': NotRequired[Literal['LIVE', 'SOLD', 'ALL']],
    'allow_offers': NotRequired[bool],
    'has_offers': NotRequired[bool],
    'great_price': NotRequired[bool],
    'min_price': NotRequired[float],
    'max_price': NotRequired[float],
    'min_year': NotRequired[int],
    'max_year': NotRequired[int],
    'min_grade': NotRequired[float],
    'max_grade': NotRequired[float],
    'sort': NotRequired[Literal['recommended', 'recently_added', 'best_deals', 'lot_number', 'lowest_price', 'highest_price', 'best_value', 'earliest_year', 'latest_year', 'earliest_sale_date', 'latest_sale_date']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

FanaticscollectSearchStreamParams = TypedDict('FanaticscollectSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
    'marketplace': NotRequired[Literal['WEEKLY', 'PREMIER', 'FIXED']],
    'category_parent': NotRequired[Literal['Sports Cards', 'Trading Card Games', 'Other', 'Video Games', 'Comics']],
    'sub_category': NotRequired[str],
    'grading_service': NotRequired[Literal['Ungraded', 'CGC', 'PSA', 'BGS', 'SGC', 'Other Approved', 'PSA/DNA', 'CSG', 'MBA', 'PSA_DNA', 'BVG', 'OTHER_APPROVED', 'BCCG', 'WATA', 'GAI', 'VGA', 'CBCS', 'UDA', 'CAC', 'KSA', 'PCGS']],
    'certified_seller': NotRequired[str],
    'seller_id': NotRequired[str],
    'brand': NotRequired[str],
    'auction_urn': NotRequired[str],
    'status': NotRequired[Literal['LIVE', 'SOLD', 'ALL']],
    'allow_offers': NotRequired[bool],
    'has_offers': NotRequired[bool],
    'great_price': NotRequired[bool],
    'min_price': NotRequired[float],
    'max_price': NotRequired[float],
    'min_year': NotRequired[int],
    'max_year': NotRequired[int],
    'min_grade': NotRequired[float],
    'max_grade': NotRequired[float],
    'sort': NotRequired[Literal['recommended', 'recently_added', 'best_deals', 'lot_number', 'lowest_price', 'highest_price', 'best_value', 'earliest_year', 'latest_year', 'earliest_sale_date', 'latest_sale_date']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

FanaticscollectSoldItemsDefaultParams = TypedDict('FanaticscollectSoldItemsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'title': NotRequired[str],
    'category': NotRequired[Literal['Trading Cards', 'Baseball', 'Basketball', 'Football', 'Hockey', 'Golf', 'Boxing & MMA', 'Soccer', 'Tennis', 'Racing', 'Misc Sports', 'Non-Sport', 'Yu-Gi-Oh!', 'Magic The Gathering', 'Pokémon', 'Collectible Card Games', 'Miscellaneous', 'Memorabilia', 'Photos', 'Comics', 'Tickets', 'Coins', 'Video Games']],
    'grading_service': NotRequired[Literal['PSA', 'SGC', 'BGS', 'BVG', 'BCCG', 'CGC', 'CSG', 'ungraded']],
    'eye_appeal_grade': NotRequired[Literal['Eye Appeal - A', 'Eye Appeal - E', 'Eye Appeal - S']],
    'min_year': NotRequired[int],
    'max_year': NotRequired[int],
    'min_price': NotRequired[float],
    'max_price': NotRequired[float],
    'sort': NotRequired[Literal['sold_date_desc', 'highest_price', 'lowest_price']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

FanaticscollectSoldItemsTextResponseParams = TypedDict('FanaticscollectSoldItemsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'title': NotRequired[str],
    'category': NotRequired[Literal['Trading Cards', 'Baseball', 'Basketball', 'Football', 'Hockey', 'Golf', 'Boxing & MMA', 'Soccer', 'Tennis', 'Racing', 'Misc Sports', 'Non-Sport', 'Yu-Gi-Oh!', 'Magic The Gathering', 'Pokémon', 'Collectible Card Games', 'Miscellaneous', 'Memorabilia', 'Photos', 'Comics', 'Tickets', 'Coins', 'Video Games']],
    'grading_service': NotRequired[Literal['PSA', 'SGC', 'BGS', 'BVG', 'BCCG', 'CGC', 'CSG', 'ungraded']],
    'eye_appeal_grade': NotRequired[Literal['Eye Appeal - A', 'Eye Appeal - E', 'Eye Appeal - S']],
    'min_year': NotRequired[int],
    'max_year': NotRequired[int],
    'min_price': NotRequired[float],
    'max_price': NotRequired[float],
    'sort': NotRequired[Literal['sold_date_desc', 'highest_price', 'lowest_price']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

FanaticscollectSoldItemsStreamParams = TypedDict('FanaticscollectSoldItemsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'title': NotRequired[str],
    'category': NotRequired[Literal['Trading Cards', 'Baseball', 'Basketball', 'Football', 'Hockey', 'Golf', 'Boxing & MMA', 'Soccer', 'Tennis', 'Racing', 'Misc Sports', 'Non-Sport', 'Yu-Gi-Oh!', 'Magic The Gathering', 'Pokémon', 'Collectible Card Games', 'Miscellaneous', 'Memorabilia', 'Photos', 'Comics', 'Tickets', 'Coins', 'Video Games']],
    'grading_service': NotRequired[Literal['PSA', 'SGC', 'BGS', 'BVG', 'BCCG', 'CGC', 'CSG', 'ungraded']],
    'eye_appeal_grade': NotRequired[Literal['Eye Appeal - A', 'Eye Appeal - E', 'Eye Appeal - S']],
    'min_year': NotRequired[int],
    'max_year': NotRequired[int],
    'min_price': NotRequired[float],
    'max_price': NotRequired[float],
    'sort': NotRequired[Literal['sold_date_desc', 'highest_price', 'lowest_price']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

FanaticscollectTrendingSearchesDefaultParams = TypedDict('FanaticscollectTrendingSearchesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'limit': NotRequired[int],
}, total=False)

FanaticscollectTrendingSearchesTextResponseParams = TypedDict('FanaticscollectTrendingSearchesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'limit': NotRequired[int],
}, total=False)

FanaticscollectTrendingSearchesStreamParams = TypedDict('FanaticscollectTrendingSearchesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'limit': NotRequired[int],
}, total=False)
