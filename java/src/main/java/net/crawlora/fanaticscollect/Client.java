package net.crawlora.fanaticscollect;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the Fanatics Collect endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 15;
    public static final List<String> OPERATION_IDS = List.of(
            "fanaticscollect-auctions",
            "fanaticscollect-categories",
            "fanaticscollect-instant-pack-release",
            "fanaticscollect-instant-pack-releases",
            "fanaticscollect-instant-rips-categories",
            "fanaticscollect-instant-rips-pack-categories",
            "fanaticscollect-instant-rips-pack-checklist",
            "fanaticscollect-instant-rips-packs",
            "fanaticscollect-listing",
            "fanaticscollect-newsroom",
            "fanaticscollect-newsroom-filters",
            "fanaticscollect-recently-ripped",
            "fanaticscollect-search",
            "fanaticscollect-sold-items",
            "fanaticscollect-trending-searches"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("fanaticscollect-auctions", new Operation("fanaticscollect-auctions", "GET", "/fanaticscollect/auctions", Map.of(), List.of("application/json")));
        operations.put("fanaticscollect-categories", new Operation("fanaticscollect-categories", "GET", "/fanaticscollect/categories", Map.of(), List.of("application/json")));
        operations.put("fanaticscollect-instant-pack-release", new Operation("fanaticscollect-instant-pack-release", "GET", "/fanaticscollect/instant-packs/release", Map.ofEntries(Map.entry("checklist_id", new Param("checklist_id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("fanaticscollect-instant-pack-releases", new Operation("fanaticscollect-instant-pack-releases", "GET", "/fanaticscollect/instant-packs/releases", Map.of(), List.of("application/json")));
        operations.put("fanaticscollect-instant-rips-categories", new Operation("fanaticscollect-instant-rips-categories", "GET", "/fanaticscollect/instant-rips/categories", Map.of(), List.of("application/json")));
        operations.put("fanaticscollect-instant-rips-pack-categories", new Operation("fanaticscollect-instant-rips-pack-categories", "GET", "/fanaticscollect/instant-rips/pack-categories", Map.of(), List.of("application/json")));
        operations.put("fanaticscollect-instant-rips-pack-checklist", new Operation("fanaticscollect-instant-rips-pack-checklist", "GET", "/fanaticscollect/instant-rips/pack-checklist", Map.ofEntries(Map.entry("checklist_id", new Param("checklist_id", "query", true, "string", List.of(), "csv")), Map.entry("tier", new Param("tier", "query", false, "string", List.of("BASE", "CHASE", "GRAIL"), "csv")), Map.entry("cursor", new Param("cursor", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("fanaticscollect-instant-rips-packs", new Operation("fanaticscollect-instant-rips-packs", "GET", "/fanaticscollect/instant-rips/packs", Map.ofEntries(Map.entry("category_id", new Param("category_id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("fanaticscollect-recently-ripped", new Operation("fanaticscollect-recently-ripped", "GET", "/fanaticscollect/instant-rips/recently-ripped", Map.ofEntries(Map.entry("checklist_id", new Param("checklist_id", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("fanaticscollect-listing", new Operation("fanaticscollect-listing", "GET", "/fanaticscollect/listing/{id}", Map.ofEntries(Map.entry("id", new Param("id", "path", true, "string", List.of(), "csv")), Map.entry("type", new Param("type", "query", false, "string", List.of("WEEKLY", "PREMIER", "FIXED"), "csv"))), List.of("application/json")));
        operations.put("fanaticscollect-newsroom", new Operation("fanaticscollect-newsroom", "GET", "/fanaticscollect/newsroom", Map.ofEntries(Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("category", new Param("category", "query", false, "string", List.of(), "csv")), Map.entry("tags", new Param("tags", "query", false, "string", List.of(), "csv")), Map.entry("sort_by", new Param("sort_by", "query", false, "string", List.of("newest", "oldest"), "csv"))), List.of("application/json")));
        operations.put("fanaticscollect-newsroom-filters", new Operation("fanaticscollect-newsroom-filters", "GET", "/fanaticscollect/newsroom/filters", Map.of(), List.of("application/json")));
        operations.put("fanaticscollect-search", new Operation("fanaticscollect-search", "GET", "/fanaticscollect/search", Map.ofEntries(Map.entry("q", new Param("q", "query", false, "string", List.of(), "csv")), Map.entry("marketplace", new Param("marketplace", "query", false, "string", List.of("WEEKLY", "PREMIER", "FIXED"), "csv")), Map.entry("category_parent", new Param("category_parent", "query", false, "string", List.of("Sports Cards", "Trading Card Games", "Other", "Video Games", "Comics"), "csv")), Map.entry("sub_category", new Param("sub_category", "query", false, "string", List.of(), "csv")), Map.entry("grading_service", new Param("grading_service", "query", false, "string", List.of("Ungraded", "CGC", "PSA", "BGS", "SGC", "Other Approved", "PSA/DNA", "CSG", "MBA", "PSA_DNA", "BVG", "OTHER_APPROVED", "BCCG", "WATA", "GAI", "VGA", "CBCS", "UDA", "CAC", "KSA", "PCGS"), "csv")), Map.entry("certified_seller", new Param("certified_seller", "query", false, "string", List.of(), "csv")), Map.entry("seller_id", new Param("seller_id", "query", false, "string", List.of(), "csv")), Map.entry("brand", new Param("brand", "query", false, "string", List.of(), "csv")), Map.entry("auction_urn", new Param("auction_urn", "query", false, "string", List.of(), "csv")), Map.entry("status", new Param("status", "query", false, "string", List.of("LIVE", "SOLD", "ALL"), "csv")), Map.entry("allow_offers", new Param("allow_offers", "query", false, "boolean", List.of(), "csv")), Map.entry("has_offers", new Param("has_offers", "query", false, "boolean", List.of(), "csv")), Map.entry("great_price", new Param("great_price", "query", false, "boolean", List.of(), "csv")), Map.entry("min_price", new Param("min_price", "query", false, "number", List.of(), "csv")), Map.entry("max_price", new Param("max_price", "query", false, "number", List.of(), "csv")), Map.entry("min_year", new Param("min_year", "query", false, "integer", List.of(), "csv")), Map.entry("max_year", new Param("max_year", "query", false, "integer", List.of(), "csv")), Map.entry("min_grade", new Param("min_grade", "query", false, "number", List.of(), "csv")), Map.entry("max_grade", new Param("max_grade", "query", false, "number", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("recommended", "recently_added", "best_deals", "lot_number", "lowest_price", "highest_price", "best_value", "earliest_year", "latest_year", "earliest_sale_date", "latest_sale_date"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("per_page", new Param("per_page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("fanaticscollect-sold-items", new Operation("fanaticscollect-sold-items", "GET", "/fanaticscollect/sold-items", Map.ofEntries(Map.entry("title", new Param("title", "query", false, "string", List.of(), "csv")), Map.entry("category", new Param("category", "query", false, "string", List.of("Trading Cards", "Baseball", "Basketball", "Football", "Hockey", "Golf", "Boxing & MMA", "Soccer", "Tennis", "Racing", "Misc Sports", "Non-Sport", "Yu-Gi-Oh!", "Magic The Gathering", "Pokémon", "Collectible Card Games", "Miscellaneous", "Memorabilia", "Photos", "Comics", "Tickets", "Coins", "Video Games"), "csv")), Map.entry("grading_service", new Param("grading_service", "query", false, "string", List.of("PSA", "SGC", "BGS", "BVG", "BCCG", "CGC", "CSG", "ungraded"), "csv")), Map.entry("eye_appeal_grade", new Param("eye_appeal_grade", "query", false, "string", List.of("Eye Appeal - A", "Eye Appeal - E", "Eye Appeal - S"), "csv")), Map.entry("min_year", new Param("min_year", "query", false, "integer", List.of(), "csv")), Map.entry("max_year", new Param("max_year", "query", false, "integer", List.of(), "csv")), Map.entry("min_price", new Param("min_price", "query", false, "number", List.of(), "csv")), Map.entry("max_price", new Param("max_price", "query", false, "number", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("sold_date_desc", "highest_price", "lowest_price"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("per_page", new Param("per_page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("fanaticscollect-trending-searches", new Operation("fanaticscollect-trending-searches", "GET", "/fanaticscollect/trending-searches", Map.ofEntries(Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown Fanatics Collect operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (post) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (post) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object auctions(Map<String, ?> params) { return request("fanaticscollect-auctions", params); }
    public Object categories(Map<String, ?> params) { return request("fanaticscollect-categories", params); }
    public Object instantPackRelease(Map<String, ?> params) { return request("fanaticscollect-instant-pack-release", params); }
    public Object instantPackReleases(Map<String, ?> params) { return request("fanaticscollect-instant-pack-releases", params); }
    public Object instantRipsCategories(Map<String, ?> params) { return request("fanaticscollect-instant-rips-categories", params); }
    public Object instantRipsPackCategories(Map<String, ?> params) { return request("fanaticscollect-instant-rips-pack-categories", params); }
    public Object instantRipsPackChecklist(Map<String, ?> params) { return request("fanaticscollect-instant-rips-pack-checklist", params); }
    public Object instantRipsPacks(Map<String, ?> params) { return request("fanaticscollect-instant-rips-packs", params); }
    public Object recentlyRipped(Map<String, ?> params) { return request("fanaticscollect-recently-ripped", params); }
    public Object listing(Map<String, ?> params) { return request("fanaticscollect-listing", params); }
    public Object newsroom(Map<String, ?> params) { return request("fanaticscollect-newsroom", params); }
    public Object newsroomFilters(Map<String, ?> params) { return request("fanaticscollect-newsroom-filters", params); }
    public Object search(Map<String, ?> params) { return request("fanaticscollect-search", params); }
    public Object soldItems(Map<String, ?> params) { return request("fanaticscollect-sold-items", params); }
    public Object trendingSearches(Map<String, ?> params) { return request("fanaticscollect-trending-searches", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}
