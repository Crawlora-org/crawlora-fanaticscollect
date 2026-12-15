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

export class FanaticsCollectClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  auctions(params?: OperationParamsMap["fanaticscollect-auctions"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  categories(params?: OperationParamsMap["fanaticscollect-categories"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  instantPackRelease(params: OperationParamsMap["fanaticscollect-instant-pack-release"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  instantPackReleases(params?: OperationParamsMap["fanaticscollect-instant-pack-releases"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  instantRipsCategories(params?: OperationParamsMap["fanaticscollect-instant-rips-categories"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  instantRipsPackCategories(params?: OperationParamsMap["fanaticscollect-instant-rips-pack-categories"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  instantRipsPackChecklist(params: OperationParamsMap["fanaticscollect-instant-rips-pack-checklist"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  instantRipsPacks(params: OperationParamsMap["fanaticscollect-instant-rips-packs"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  recentlyRipped(params?: OperationParamsMap["fanaticscollect-recently-ripped"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  listing(params: OperationParamsMap["fanaticscollect-listing"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  newsroom(params?: OperationParamsMap["fanaticscollect-newsroom"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  newsroomFilters(params?: OperationParamsMap["fanaticscollect-newsroom-filters"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  search(params?: OperationParamsMap["fanaticscollect-search"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  soldItems(params?: OperationParamsMap["fanaticscollect-sold-items"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  trendingSearches(params?: OperationParamsMap["fanaticscollect-trending-searches"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  auctions(params?: OperationParamsMap["fanaticscollect-auctions"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  categories(params?: OperationParamsMap["fanaticscollect-categories"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  instantPackRelease(params: OperationParamsMap["fanaticscollect-instant-pack-release"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  instantPackReleases(params?: OperationParamsMap["fanaticscollect-instant-pack-releases"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  instantRipsCategories(params?: OperationParamsMap["fanaticscollect-instant-rips-categories"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  instantRipsPackCategories(params?: OperationParamsMap["fanaticscollect-instant-rips-pack-categories"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  instantRipsPackChecklist(params: OperationParamsMap["fanaticscollect-instant-rips-pack-checklist"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  instantRipsPacks(params: OperationParamsMap["fanaticscollect-instant-rips-packs"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  recentlyRipped(params?: OperationParamsMap["fanaticscollect-recently-ripped"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  listing(params: OperationParamsMap["fanaticscollect-listing"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  newsroom(params?: OperationParamsMap["fanaticscollect-newsroom"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  newsroomFilters(params?: OperationParamsMap["fanaticscollect-newsroom-filters"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  search(params?: OperationParamsMap["fanaticscollect-search"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  soldItems(params?: OperationParamsMap["fanaticscollect-sold-items"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  trendingSearches(params?: OperationParamsMap["fanaticscollect-trending-searches"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  auctions(...args: OperationRequestArgs<"fanaticscollect-auctions">): Promise<OperationResponseMap["fanaticscollect-auctions"]>;
  categories(...args: OperationRequestArgs<"fanaticscollect-categories">): Promise<OperationResponseMap["fanaticscollect-categories"]>;
  instantPackRelease(...args: OperationRequestArgs<"fanaticscollect-instant-pack-release">): Promise<OperationResponseMap["fanaticscollect-instant-pack-release"]>;
  instantPackReleases(...args: OperationRequestArgs<"fanaticscollect-instant-pack-releases">): Promise<OperationResponseMap["fanaticscollect-instant-pack-releases"]>;
  instantRipsCategories(...args: OperationRequestArgs<"fanaticscollect-instant-rips-categories">): Promise<OperationResponseMap["fanaticscollect-instant-rips-categories"]>;
  instantRipsPackCategories(...args: OperationRequestArgs<"fanaticscollect-instant-rips-pack-categories">): Promise<OperationResponseMap["fanaticscollect-instant-rips-pack-categories"]>;
  instantRipsPackChecklist(...args: OperationRequestArgs<"fanaticscollect-instant-rips-pack-checklist">): Promise<OperationResponseMap["fanaticscollect-instant-rips-pack-checklist"]>;
  instantRipsPacks(...args: OperationRequestArgs<"fanaticscollect-instant-rips-packs">): Promise<OperationResponseMap["fanaticscollect-instant-rips-packs"]>;
  recentlyRipped(...args: OperationRequestArgs<"fanaticscollect-recently-ripped">): Promise<OperationResponseMap["fanaticscollect-recently-ripped"]>;
  listing(...args: OperationRequestArgs<"fanaticscollect-listing">): Promise<OperationResponseMap["fanaticscollect-listing"]>;
  newsroom(...args: OperationRequestArgs<"fanaticscollect-newsroom">): Promise<OperationResponseMap["fanaticscollect-newsroom"]>;
  newsroomFilters(...args: OperationRequestArgs<"fanaticscollect-newsroom-filters">): Promise<OperationResponseMap["fanaticscollect-newsroom-filters"]>;
  search(...args: OperationRequestArgs<"fanaticscollect-search">): Promise<OperationResponseMap["fanaticscollect-search"]>;
  soldItems(...args: OperationRequestArgs<"fanaticscollect-sold-items">): Promise<OperationResponseMap["fanaticscollect-sold-items"]>;
  trendingSearches(...args: OperationRequestArgs<"fanaticscollect-trending-searches">): Promise<OperationResponseMap["fanaticscollect-trending-searches"]>;
}
export { FanaticsCollectClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default FanaticsCollectClient;
