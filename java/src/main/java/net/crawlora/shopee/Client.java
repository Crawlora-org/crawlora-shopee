package net.crawlora.shopee;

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

/** Client for the Shopee endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 15;
    public static final List<String> OPERATION_IDS = List.of(
            "shopee-banners",
            "shopee-categories",
            "shopee-category-detail",
            "shopee-flash-sale",
            "shopee-footer",
            "shopee-home",
            "shopee-home-categories",
            "shopee-location-filters",
            "shopee-mall-categories",
            "shopee-prefills",
            "shopee-search-filters",
            "shopee-search-hints",
            "shopee-shop-info",
            "shopee-shops",
            "shopee-suggest"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("shopee-banners", new Operation("shopee-banners", "GET", "/shopee/banners", Map.ofEntries(Map.entry("region", new Param("region", "query", false, "string", List.of("my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"), "csv")), Map.entry("slot", new Param("slot", "query", false, "string", List.of("HOME_CAROUSEL_01", "HOME_SKINNY_01", "HOME_NUZ_CAROUSEL_01", "HOME_FLOATING", "HOME_POPUP_01", "HOME_MALL_01"), "csv")), Map.entry("space_key", new Param("space_key", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("shopee-categories", new Operation("shopee-categories", "GET", "/shopee/categories", Map.ofEntries(Map.entry("region", new Param("region", "query", false, "string", List.of("my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"), "csv"))), List.of("application/json")));
        operations.put("shopee-category-detail", new Operation("shopee-category-detail", "GET", "/shopee/category-detail", Map.ofEntries(Map.entry("region", new Param("region", "query", false, "string", List.of("my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"), "csv")), Map.entry("catids", new Param("catids", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("shopee-flash-sale", new Operation("shopee-flash-sale", "GET", "/shopee/flash-sale", Map.ofEntries(Map.entry("region", new Param("region", "query", false, "string", List.of("my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("shopee-footer", new Operation("shopee-footer", "GET", "/shopee/footer", Map.ofEntries(Map.entry("region", new Param("region", "query", false, "string", List.of("my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"), "csv"))), List.of("application/json")));
        operations.put("shopee-home", new Operation("shopee-home", "GET", "/shopee/home", Map.ofEntries(Map.entry("region", new Param("region", "query", false, "string", List.of("my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"), "csv"))), List.of("application/json")));
        operations.put("shopee-home-categories", new Operation("shopee-home-categories", "GET", "/shopee/home-categories", Map.ofEntries(Map.entry("region", new Param("region", "query", false, "string", List.of("my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"), "csv"))), List.of("application/json")));
        operations.put("shopee-location-filters", new Operation("shopee-location-filters", "GET", "/shopee/location-filters", Map.ofEntries(Map.entry("region", new Param("region", "query", false, "string", List.of("my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"), "csv"))), List.of("application/json")));
        operations.put("shopee-mall-categories", new Operation("shopee-mall-categories", "GET", "/shopee/mall-categories", Map.ofEntries(Map.entry("region", new Param("region", "query", false, "string", List.of("my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"), "csv"))), List.of("application/json")));
        operations.put("shopee-prefills", new Operation("shopee-prefills", "GET", "/shopee/prefills", Map.ofEntries(Map.entry("region", new Param("region", "query", false, "string", List.of("my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"), "csv"))), List.of("application/json")));
        operations.put("shopee-search-filters", new Operation("shopee-search-filters", "GET", "/shopee/search-filters", Map.ofEntries(Map.entry("region", new Param("region", "query", false, "string", List.of("my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"), "csv")), Map.entry("keyword", new Param("keyword", "query", false, "string", List.of(), "csv")), Map.entry("category", new Param("category", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("shopee-search-hints", new Operation("shopee-search-hints", "GET", "/shopee/search-hints", Map.ofEntries(Map.entry("region", new Param("region", "query", false, "string", List.of("my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"), "csv")), Map.entry("keyword", new Param("keyword", "query", true, "string", List.of(), "csv")), Map.entry("version", new Param("version", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("shopee-shop-info", new Operation("shopee-shop-info", "GET", "/shopee/shop-info", Map.ofEntries(Map.entry("region", new Param("region", "query", false, "string", List.of("my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"), "csv")), Map.entry("shop_id", new Param("shop_id", "query", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("shopee-shops", new Operation("shopee-shops", "GET", "/shopee/shops", Map.ofEntries(Map.entry("region", new Param("region", "query", false, "string", List.of("my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("shopee-suggest", new Operation("shopee-suggest", "GET", "/shopee/suggest", Map.ofEntries(Map.entry("region", new Param("region", "query", false, "string", List.of("my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"), "csv")), Map.entry("keyword", new Param("keyword", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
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
        if (operation == null) throw new IllegalArgumentException("unknown Shopee operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        boolean hasBodyParam = !operation.bodyParam().isEmpty();
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (hasBodyParam) {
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
        if (hasBodyParam) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else if (post) {
            builder.POST(HttpRequest.BodyPublishers.noBody());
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

    public Object banners(Map<String, ?> params) { return request("shopee-banners", params); }
    public Object categories(Map<String, ?> params) { return request("shopee-categories", params); }
    public Object categoryDetail(Map<String, ?> params) { return request("shopee-category-detail", params); }
    public Object flashSale(Map<String, ?> params) { return request("shopee-flash-sale", params); }
    public Object footer(Map<String, ?> params) { return request("shopee-footer", params); }
    public Object home(Map<String, ?> params) { return request("shopee-home", params); }
    public Object homeCategories(Map<String, ?> params) { return request("shopee-home-categories", params); }
    public Object locationFilters(Map<String, ?> params) { return request("shopee-location-filters", params); }
    public Object mallCategories(Map<String, ?> params) { return request("shopee-mall-categories", params); }
    public Object prefills(Map<String, ?> params) { return request("shopee-prefills", params); }
    public Object searchFilters(Map<String, ?> params) { return request("shopee-search-filters", params); }
    public Object searchHints(Map<String, ?> params) { return request("shopee-search-hints", params); }
    public Object shopInfo(Map<String, ?> params) { return request("shopee-shop-info", params); }
    public Object shops(Map<String, ?> params) { return request("shopee-shops", params); }
    public Object suggest(Map<String, ?> params) { return request("shopee-suggest", params); }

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
