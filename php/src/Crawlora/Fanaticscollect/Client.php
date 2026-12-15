<?php

declare(strict_types=1);

namespace Crawlora\Fanaticscollect;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'fanaticscollect';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 15;
    public const OPERATION_IDS = ["fanaticscollect-auctions", "fanaticscollect-categories", "fanaticscollect-instant-pack-release", "fanaticscollect-instant-pack-releases", "fanaticscollect-instant-rips-categories", "fanaticscollect-instant-rips-pack-categories", "fanaticscollect-instant-rips-pack-checklist", "fanaticscollect-instant-rips-packs", "fanaticscollect-listing", "fanaticscollect-newsroom", "fanaticscollect-newsroom-filters", "fanaticscollect-recently-ripped", "fanaticscollect-search", "fanaticscollect-sold-items", "fanaticscollect-trending-searches"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"fanaticscollect-auctions": {"bodyParam": null, "bodyRequired": false, "id": "fanaticscollect-auctions", "method": "GET", "params": [], "path": "/fanaticscollect/auctions", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "fanaticscollect-categories": {"bodyParam": null, "bodyRequired": false, "id": "fanaticscollect-categories", "method": "GET", "params": [], "path": "/fanaticscollect/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "fanaticscollect-instant-pack-release": {"bodyParam": null, "bodyRequired": false, "id": "fanaticscollect-instant-pack-release", "method": "GET", "params": [{"description": "Checklist UUID from Instant Pack releases", "in": "query", "name": "checklist_id", "required": true, "type": "string", "x-example": "abab8822-3131-4fb9-a535-49b9a1e7673a"}], "path": "/fanaticscollect/instant-packs/release", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "checklist_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "fanaticscollect-instant-pack-releases": {"bodyParam": null, "bodyRequired": false, "id": "fanaticscollect-instant-pack-releases", "method": "GET", "params": [], "path": "/fanaticscollect/instant-packs/releases", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "fanaticscollect-instant-rips-categories": {"bodyParam": null, "bodyRequired": false, "id": "fanaticscollect-instant-rips-categories", "method": "GET", "params": [], "path": "/fanaticscollect/instant-rips/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "fanaticscollect-instant-rips-pack-categories": {"bodyParam": null, "bodyRequired": false, "id": "fanaticscollect-instant-rips-pack-categories", "method": "GET", "params": [], "path": "/fanaticscollect/instant-rips/pack-categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "fanaticscollect-instant-rips-pack-checklist": {"bodyParam": null, "bodyRequired": false, "id": "fanaticscollect-instant-rips-pack-checklist", "method": "GET", "params": [{"description": "Checklist UUID from the Instant Rips pack catalog", "in": "query", "name": "checklist_id", "required": true, "type": "string", "x-example": "24863312-ea79-42d5-ae75-830b3adf75ee"}, {"description": "Optional checklist tier", "enum": ["BASE", "CHASE", "GRAIL"], "in": "query", "name": "tier", "type": "string", "x-example": "GRAIL"}, {"description": "Opaque next_cursor from the previous page", "in": "query", "name": "cursor", "type": "string"}], "path": "/fanaticscollect/instant-rips/pack-checklist", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "checklist_id", "required": true, "type": "string"}, {"enum": ["BASE", "CHASE", "GRAIL"], "in": "query", "name": "tier", "type": "string"}, {"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "fanaticscollect-instant-rips-packs": {"bodyParam": null, "bodyRequired": false, "id": "fanaticscollect-instant-rips-packs", "method": "GET", "params": [{"description": "Pack category UUID from pack category discovery", "in": "query", "name": "category_id", "required": true, "type": "string", "x-example": "7474adad-381b-442b-b82a-45425f666ce7"}], "path": "/fanaticscollect/instant-rips/packs", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "fanaticscollect-listing": {"bodyParam": null, "bodyRequired": false, "id": "fanaticscollect-listing", "method": "GET", "params": [{"description": "Listing UUID", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "1e389d12-6f23-11ed-9d8b-0a58a9feac02"}, {"description": "Listing type. Default: WEEKLY", "enum": ["WEEKLY", "PREMIER", "FIXED"], "in": "query", "name": "type", "type": "string"}], "path": "/fanaticscollect/listing/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [{"enum": ["WEEKLY", "PREMIER", "FIXED"], "in": "query", "name": "type", "type": "string"}], "security": ["ApiKeyAuth"]}, "fanaticscollect-newsroom": {"bodyParam": null, "bodyRequired": false, "id": "fanaticscollect-newsroom", "method": "GET", "params": [{"description": "1-based page number", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Category ID or hyphen-separated IDs", "in": "query", "name": "category", "type": "string", "x-example": "14-12"}, {"description": "Tag ID or hyphen-separated IDs", "in": "query", "name": "tags", "type": "string", "x-example": "57"}, {"description": "Publication sort order", "enum": ["newest", "oldest"], "in": "query", "name": "sort_by", "type": "string", "x-example": "newest"}], "path": "/fanaticscollect/newsroom", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "category", "type": "string"}, {"in": "query", "name": "tags", "type": "string"}, {"enum": ["newest", "oldest"], "in": "query", "name": "sort_by", "type": "string"}], "security": ["ApiKeyAuth"]}, "fanaticscollect-newsroom-filters": {"bodyParam": null, "bodyRequired": false, "id": "fanaticscollect-newsroom-filters", "method": "GET", "params": [], "path": "/fanaticscollect/newsroom/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "fanaticscollect-recently-ripped": {"bodyParam": null, "bodyRequired": false, "id": "fanaticscollect-recently-ripped", "method": "GET", "params": [{"description": "Pack checklist UUID from the pack catalog", "in": "query", "name": "checklist_id", "type": "string", "x-example": "24863312-ea79-42d5-ae75-830b3adf75ee"}], "path": "/fanaticscollect/instant-rips/recently-ripped", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "checklist_id", "type": "string"}], "security": ["ApiKeyAuth"]}, "fanaticscollect-search": {"bodyParam": null, "bodyRequired": false, "id": "fanaticscollect-search", "method": "GET", "params": [{"description": "Free-text search across title, brand, subject, and set", "in": "query", "name": "q", "type": "string", "x-example": "aaron judge"}, {"description": "Listing type. Omit to search all three.", "enum": ["WEEKLY", "PREMIER", "FIXED"], "in": "query", "name": "marketplace", "type": "string"}, {"description": "Top-level category", "enum": ["Sports Cards", "Trading Card Games", "Other", "Video Games", "Comics"], "in": "query", "name": "category_parent", "type": "string"}, {"description": "A parent > child category path (or just the child name), e.g. \\", "in": "query", "name": "sub_category", "type": "string"}, {"description": "Grading/authentication service", "enum": ["Ungraded", "CGC", "PSA", "BGS", "SGC", "Other Approved", "PSA/DNA", "CSG", "MBA", "PSA_DNA", "BVG", "OTHER_APPROVED", "BCCG", "WATA", "GAI", "VGA", "CBCS", "UDA", "CAC", "KSA", "PCGS"], "in": "query", "name": "grading_service", "type": "string"}, {"description": "Exact seller/shop name (case-insensitive). Not a fixed enum -- match a name from a prior Search result's certified_seller field.", "in": "query", "name": "certified_seller", "type": "string", "x-example": "Fanatics Collect"}, {"description": "Exact seller id (UUID) -- browse everything one seller has listed. Not a fixed enum; match a prior Search result's seller_id field.", "in": "query", "name": "seller_id", "type": "string", "x-example": "4216b44a-9696-4263-96c3-5f58eeb9a316"}, {"description": "Exact brand/subject facet value (case-insensitive), e.g. a player, character, or set name. Not a fixed enum; match a prior Search result's brand field.", "in": "query", "name": "brand", "type": "string", "x-example": "Michael Jordan"}, {"description": "Browse every lot in one specific weekly or premier auction event. Not a fixed enum; copy the exact value from a prior Search result's auction_urn field. Only WEEKLY/PREMIER listings carry one.", "in": "query", "name": "auction_urn", "type": "string", "x-example": "WEEKLY:fb70389e-1c67-11f1-90df-0ab83224f98f"}, {"description": "Listing status. Default LIVE.", "enum": ["LIVE", "SOLD", "ALL"], "in": "query", "name": "status", "type": "string"}, {"description": "Filter for listings the seller accepts offers on", "in": "query", "name": "allow_offers", "type": "boolean"}, {"description": "Filter for listings with at least one active offer pending", "in": "query", "name": "has_offers", "type": "boolean"}, {"description": "Filter for listings Fanatics Collect itself flags as a great price vs. guide value", "in": "query", "name": "great_price", "type": "boolean"}, {"description": "Minimum current price/bid, inclusive", "in": "query", "name": "min_price", "type": "number"}, {"description": "Maximum current price/bid, inclusive", "in": "query", "name": "max_price", "type": "number"}, {"description": "Minimum card/item year, inclusive", "in": "query", "name": "min_year", "type": "integer"}, {"description": "Maximum card/item year, inclusive", "in": "query", "name": "max_year", "type": "integer"}, {"description": "Minimum numeric grade, inclusive", "in": "query", "name": "min_grade", "type": "number"}, {"description": "Maximum numeric grade, inclusive", "in": "query", "name": "max_grade", "type": "number"}, {"description": "Result order. Default best_value.", "enum": ["recommended", "recently_added", "best_deals", "lot_number", "lowest_price", "highest_price", "best_value", "earliest_year", "latest_year", "earliest_sale_date", "latest_sale_date"], "in": "query", "name": "sort", "type": "string"}, {"description": "1-based page number, default 1", "in": "query", "name": "page", "type": "integer"}, {"description": "Results per page, default 24, max 100", "in": "query", "name": "per_page", "type": "integer"}], "path": "/fanaticscollect/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"enum": ["WEEKLY", "PREMIER", "FIXED"], "in": "query", "name": "marketplace", "type": "string"}, {"enum": ["Sports Cards", "Trading Card Games", "Other", "Video Games", "Comics"], "in": "query", "name": "category_parent", "type": "string"}, {"in": "query", "name": "sub_category", "type": "string"}, {"enum": ["Ungraded", "CGC", "PSA", "BGS", "SGC", "Other Approved", "PSA/DNA", "CSG", "MBA", "PSA_DNA", "BVG", "OTHER_APPROVED", "BCCG", "WATA", "GAI", "VGA", "CBCS", "UDA", "CAC", "KSA", "PCGS"], "in": "query", "name": "grading_service", "type": "string"}, {"in": "query", "name": "certified_seller", "type": "string"}, {"in": "query", "name": "seller_id", "type": "string"}, {"in": "query", "name": "brand", "type": "string"}, {"in": "query", "name": "auction_urn", "type": "string"}, {"enum": ["LIVE", "SOLD", "ALL"], "in": "query", "name": "status", "type": "string"}, {"in": "query", "name": "allow_offers", "type": "boolean"}, {"in": "query", "name": "has_offers", "type": "boolean"}, {"in": "query", "name": "great_price", "type": "boolean"}, {"in": "query", "name": "min_price", "type": "number"}, {"in": "query", "name": "max_price", "type": "number"}, {"in": "query", "name": "min_year", "type": "integer"}, {"in": "query", "name": "max_year", "type": "integer"}, {"in": "query", "name": "min_grade", "type": "number"}, {"in": "query", "name": "max_grade", "type": "number"}, {"enum": ["recommended", "recently_added", "best_deals", "lot_number", "lowest_price", "highest_price", "best_value", "earliest_year", "latest_year", "earliest_sale_date", "latest_sale_date"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "fanaticscollect-sold-items": {"bodyParam": null, "bodyRequired": false, "id": "fanaticscollect-sold-items", "method": "GET", "params": [{"description": "Free-text search across item title", "in": "query", "name": "title", "type": "string", "x-example": "aaron judge"}, {"description": "Item category", "enum": ["Trading Cards", "Baseball", "Basketball", "Football", "Hockey", "Golf", "Boxing & MMA", "Soccer", "Tennis", "Racing", "Misc Sports", "Non-Sport", "Yu-Gi-Oh!", "Magic The Gathering", "Pokémon", "Collectible Card Games", "Miscellaneous", "Memorabilia", "Photos", "Comics", "Tickets", "Coins", "Video Games"], "in": "query", "name": "category", "type": "string"}, {"description": "Grading/authentication service, including ungraded for raw items", "enum": ["PSA", "SGC", "BGS", "BVG", "BCCG", "CGC", "CSG", "ungraded"], "in": "query", "name": "grading_service", "type": "string"}, {"description": "Eye-appeal grade", "enum": ["Eye Appeal - A", "Eye Appeal - E", "Eye Appeal - S"], "in": "query", "name": "eye_appeal_grade", "type": "string"}, {"description": "Minimum card/item year, inclusive", "in": "query", "name": "min_year", "type": "integer"}, {"description": "Maximum card/item year, inclusive", "in": "query", "name": "max_year", "type": "integer"}, {"description": "Minimum sold price, inclusive", "in": "query", "name": "min_price", "type": "number"}, {"description": "Maximum sold price, inclusive", "in": "query", "name": "max_price", "type": "number"}, {"description": "Result order. Default sold_date_desc.", "enum": ["sold_date_desc", "highest_price", "lowest_price"], "in": "query", "name": "sort", "type": "string"}, {"description": "1-based page number, default 1", "in": "query", "name": "page", "type": "integer"}, {"description": "Results per page, default 20, max 50; larger values are lowered to 50", "in": "query", "name": "per_page", "type": "integer"}], "path": "/fanaticscollect/sold-items", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "title", "type": "string"}, {"enum": ["Trading Cards", "Baseball", "Basketball", "Football", "Hockey", "Golf", "Boxing & MMA", "Soccer", "Tennis", "Racing", "Misc Sports", "Non-Sport", "Yu-Gi-Oh!", "Magic The Gathering", "Pokémon", "Collectible Card Games", "Miscellaneous", "Memorabilia", "Photos", "Comics", "Tickets", "Coins", "Video Games"], "in": "query", "name": "category", "type": "string"}, {"enum": ["PSA", "SGC", "BGS", "BVG", "BCCG", "CGC", "CSG", "ungraded"], "in": "query", "name": "grading_service", "type": "string"}, {"enum": ["Eye Appeal - A", "Eye Appeal - E", "Eye Appeal - S"], "in": "query", "name": "eye_appeal_grade", "type": "string"}, {"in": "query", "name": "min_year", "type": "integer"}, {"in": "query", "name": "max_year", "type": "integer"}, {"in": "query", "name": "min_price", "type": "number"}, {"in": "query", "name": "max_price", "type": "number"}, {"enum": ["sold_date_desc", "highest_price", "lowest_price"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "fanaticscollect-trending-searches": {"bodyParam": null, "bodyRequired": false, "id": "fanaticscollect-trending-searches", "method": "GET", "params": [{"description": "Number of terms to return, 1-50, default 8", "in": "query", "name": "limit", "type": "integer", "x-example": 8}], "path": "/fanaticscollect/trending-searches", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-fanaticscollect-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function auctions(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("fanaticscollect-auctions", $params, $responseType);
    }
    public function categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("fanaticscollect-categories", $params, $responseType);
    }
    public function instant_pack_release(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("fanaticscollect-instant-pack-release", $params, $responseType);
    }
    public function instant_pack_releases(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("fanaticscollect-instant-pack-releases", $params, $responseType);
    }
    public function instant_rips_categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("fanaticscollect-instant-rips-categories", $params, $responseType);
    }
    public function instant_rips_pack_categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("fanaticscollect-instant-rips-pack-categories", $params, $responseType);
    }
    public function instant_rips_pack_checklist(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("fanaticscollect-instant-rips-pack-checklist", $params, $responseType);
    }
    public function instant_rips_packs(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("fanaticscollect-instant-rips-packs", $params, $responseType);
    }
    public function recently_ripped(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("fanaticscollect-recently-ripped", $params, $responseType);
    }
    public function listing(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("fanaticscollect-listing", $params, $responseType);
    }
    public function newsroom(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("fanaticscollect-newsroom", $params, $responseType);
    }
    public function newsroom_filters(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("fanaticscollect-newsroom-filters", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("fanaticscollect-search", $params, $responseType);
    }
    public function sold_items(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("fanaticscollect-sold-items", $params, $responseType);
    }
    public function trending_searches(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("fanaticscollect-trending-searches", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
