import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class ShopeeClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  banners(params?: OperationParamsMap["shopee-banners"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  categories(params?: OperationParamsMap["shopee-categories"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  categoryDetail(params: OperationParamsMap["shopee-category-detail"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  flashSale(params?: OperationParamsMap["shopee-flash-sale"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  footer(params?: OperationParamsMap["shopee-footer"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  home(params?: OperationParamsMap["shopee-home"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  homeCategories(params?: OperationParamsMap["shopee-home-categories"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  locationFilters(params?: OperationParamsMap["shopee-location-filters"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  mallCategories(params?: OperationParamsMap["shopee-mall-categories"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  prefills(params?: OperationParamsMap["shopee-prefills"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  searchFilters(params?: OperationParamsMap["shopee-search-filters"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  searchHints(params: OperationParamsMap["shopee-search-hints"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  shopInfo(params: OperationParamsMap["shopee-shop-info"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  shops(params?: OperationParamsMap["shopee-shops"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  suggest(params: OperationParamsMap["shopee-suggest"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  banners(params?: OperationParamsMap["shopee-banners"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  categories(params?: OperationParamsMap["shopee-categories"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  categoryDetail(params: OperationParamsMap["shopee-category-detail"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  flashSale(params?: OperationParamsMap["shopee-flash-sale"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  footer(params?: OperationParamsMap["shopee-footer"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  home(params?: OperationParamsMap["shopee-home"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  homeCategories(params?: OperationParamsMap["shopee-home-categories"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  locationFilters(params?: OperationParamsMap["shopee-location-filters"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  mallCategories(params?: OperationParamsMap["shopee-mall-categories"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  prefills(params?: OperationParamsMap["shopee-prefills"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  searchFilters(params?: OperationParamsMap["shopee-search-filters"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  searchHints(params: OperationParamsMap["shopee-search-hints"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  shopInfo(params: OperationParamsMap["shopee-shop-info"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  shops(params?: OperationParamsMap["shopee-shops"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  suggest(params: OperationParamsMap["shopee-suggest"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  banners(...args: OperationRequestArgs<"shopee-banners">): Promise<OperationResponseMap["shopee-banners"]>;
  categories(...args: OperationRequestArgs<"shopee-categories">): Promise<OperationResponseMap["shopee-categories"]>;
  categoryDetail(...args: OperationRequestArgs<"shopee-category-detail">): Promise<OperationResponseMap["shopee-category-detail"]>;
  flashSale(...args: OperationRequestArgs<"shopee-flash-sale">): Promise<OperationResponseMap["shopee-flash-sale"]>;
  footer(...args: OperationRequestArgs<"shopee-footer">): Promise<OperationResponseMap["shopee-footer"]>;
  home(...args: OperationRequestArgs<"shopee-home">): Promise<OperationResponseMap["shopee-home"]>;
  homeCategories(...args: OperationRequestArgs<"shopee-home-categories">): Promise<OperationResponseMap["shopee-home-categories"]>;
  locationFilters(...args: OperationRequestArgs<"shopee-location-filters">): Promise<OperationResponseMap["shopee-location-filters"]>;
  mallCategories(...args: OperationRequestArgs<"shopee-mall-categories">): Promise<OperationResponseMap["shopee-mall-categories"]>;
  prefills(...args: OperationRequestArgs<"shopee-prefills">): Promise<OperationResponseMap["shopee-prefills"]>;
  searchFilters(...args: OperationRequestArgs<"shopee-search-filters">): Promise<OperationResponseMap["shopee-search-filters"]>;
  searchHints(...args: OperationRequestArgs<"shopee-search-hints">): Promise<OperationResponseMap["shopee-search-hints"]>;
  shopInfo(...args: OperationRequestArgs<"shopee-shop-info">): Promise<OperationResponseMap["shopee-shop-info"]>;
  shops(...args: OperationRequestArgs<"shopee-shops">): Promise<OperationResponseMap["shopee-shops"]>;
  suggest(...args: OperationRequestArgs<"shopee-suggest">): Promise<OperationResponseMap["shopee-suggest"]>;
}
export { ShopeeClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default ShopeeClient;
