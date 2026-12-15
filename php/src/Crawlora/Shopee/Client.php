<?php

declare(strict_types=1);

namespace Crawlora\Shopee;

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

    public const PLATFORM = 'shopee';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 15;
    public const OPERATION_IDS = ["shopee-banners", "shopee-categories", "shopee-category-detail", "shopee-flash-sale", "shopee-footer", "shopee-home", "shopee-home-categories", "shopee-location-filters", "shopee-mall-categories", "shopee-prefills", "shopee-search-filters", "shopee-search-hints", "shopee-shop-info", "shopee-shops", "shopee-suggest"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"shopee-banners": {"bodyParam": null, "bodyRequired": false, "id": "shopee-banners", "method": "GET", "params": [{"description": "Shopee region: my, sg, id, th, vn, ph, tw, br, mx, co, cl (default my)", "enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string", "x-example": "my"}, {"description": "Banner slot: HOME_CAROUSEL_01, HOME_SKINNY_01, HOME_NUZ_CAROUSEL_01, HOME_FLOATING, HOME_POPUP_01, HOME_MALL_01 (default HOME_CAROUSEL_01)", "enum": ["HOME_CAROUSEL_01", "HOME_SKINNY_01", "HOME_NUZ_CAROUSEL_01", "HOME_FLOATING", "HOME_POPUP_01", "HOME_MALL_01"], "in": "query", "name": "slot", "type": "string", "x-example": "HOME_CAROUSEL_01"}, {"description": "Raw PC-<CC>-<SLOT> space key override", "in": "query", "name": "space_key", "type": "string", "x-example": "PC-MY-HOME_CAROUSEL_01"}], "path": "/shopee/banners", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string"}, {"enum": ["HOME_CAROUSEL_01", "HOME_SKINNY_01", "HOME_NUZ_CAROUSEL_01", "HOME_FLOATING", "HOME_POPUP_01", "HOME_MALL_01"], "in": "query", "name": "slot", "type": "string"}, {"in": "query", "name": "space_key", "type": "string"}], "security": ["ApiKeyAuth"]}, "shopee-categories": {"bodyParam": null, "bodyRequired": false, "id": "shopee-categories", "method": "GET", "params": [{"description": "Shopee region: my, sg, id, th, vn, ph, tw, br, mx, co, cl (default my)", "enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string", "x-example": "my"}], "path": "/shopee/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string"}], "security": ["ApiKeyAuth"]}, "shopee-category-detail": {"bodyParam": null, "bodyRequired": false, "id": "shopee-category-detail", "method": "GET", "params": [{"description": "Shopee region: my, sg, id, th, vn, ph, tw, br, mx, co, cl (default my)", "enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string", "x-example": "my"}, {"description": "Comma-separated category ids (max 20)", "in": "query", "name": "catids", "required": true, "type": "string", "x-example": "11000979,11000993"}], "path": "/shopee/category-detail", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string"}, {"in": "query", "name": "catids", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "shopee-flash-sale": {"bodyParam": null, "bodyRequired": false, "id": "shopee-flash-sale", "method": "GET", "params": [{"description": "Shopee region: my, sg, id, th, vn, ph, tw, br, mx, co, cl (default my)", "enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string", "x-example": "my"}, {"description": "Cards to return (1-60, default 20)", "in": "query", "name": "limit", "type": "integer", "x-example": 20}, {"description": "Pagination offset (0-based)", "in": "query", "name": "offset", "type": "integer", "x-example": 0}], "path": "/shopee/flash-sale", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "offset", "type": "integer"}], "security": ["ApiKeyAuth"]}, "shopee-footer": {"bodyParam": null, "bodyRequired": false, "id": "shopee-footer", "method": "GET", "params": [{"description": "Shopee region: my, sg, id, th, vn, ph, tw, br, mx, co, cl (default my)", "enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string", "x-example": "my"}], "path": "/shopee/footer", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string"}], "security": ["ApiKeyAuth"]}, "shopee-home": {"bodyParam": null, "bodyRequired": false, "id": "shopee-home", "method": "GET", "params": [{"description": "Shopee region: my, sg, id, th, vn, ph, tw, br, mx, co, cl (default my)", "enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string", "x-example": "my"}], "path": "/shopee/home", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string"}], "security": ["ApiKeyAuth"]}, "shopee-home-categories": {"bodyParam": null, "bodyRequired": false, "id": "shopee-home-categories", "method": "GET", "params": [{"description": "Shopee region: my, sg, id, th, vn, ph, tw, br, mx, co, cl (default my)", "enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string", "x-example": "my"}], "path": "/shopee/home-categories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string"}], "security": ["ApiKeyAuth"]}, "shopee-location-filters": {"bodyParam": null, "bodyRequired": false, "id": "shopee-location-filters", "method": "GET", "params": [{"description": "Shopee region: my, sg, id, th, vn, ph, tw, br, mx, co, cl (default my)", "enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string", "x-example": "my"}], "path": "/shopee/location-filters", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string"}], "security": ["ApiKeyAuth"]}, "shopee-mall-categories": {"bodyParam": null, "bodyRequired": false, "id": "shopee-mall-categories", "method": "GET", "params": [{"description": "Shopee region: my, sg, id, th, vn, ph, tw, br, mx, co, cl (default my)", "enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string", "x-example": "my"}], "path": "/shopee/mall-categories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string"}], "security": ["ApiKeyAuth"]}, "shopee-prefills": {"bodyParam": null, "bodyRequired": false, "id": "shopee-prefills", "method": "GET", "params": [{"description": "Shopee region: my, sg, id, th, vn, ph, tw, br, mx, co, cl (default my)", "enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string", "x-example": "my"}], "path": "/shopee/prefills", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string"}], "security": ["ApiKeyAuth"]}, "shopee-search-filters": {"bodyParam": null, "bodyRequired": false, "id": "shopee-search-filters", "method": "GET", "params": [{"description": "Shopee region: my, sg, id, th, vn, ph, tw, br, mx, co, cl (default my)", "enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string", "x-example": "my"}, {"description": "Keyword context (keyword or category is required)", "in": "query", "name": "keyword", "type": "string", "x-example": "headphones"}, {"description": "Category context (keyword or category is required)", "in": "query", "name": "category", "type": "string", "x-example": "11000979"}], "path": "/shopee/search-filters", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string"}, {"in": "query", "name": "keyword", "type": "string"}, {"in": "query", "name": "category", "type": "string"}], "security": ["ApiKeyAuth"]}, "shopee-search-hints": {"bodyParam": null, "bodyRequired": false, "id": "shopee-search-hints", "method": "GET", "params": [{"description": "Shopee region: my, sg, id, th, vn, ph, tw, br, mx, co, cl (default my)", "enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string", "x-example": "my"}, {"description": "Keyword prefix", "in": "query", "name": "keyword", "required": true, "type": "string", "x-example": "phone"}, {"description": "Hint protocol version: 1 or 2 (default 2)", "in": "query", "name": "version", "type": "integer", "x-example": 2}], "path": "/shopee/search-hints", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string"}, {"in": "query", "name": "keyword", "required": true, "type": "string"}, {"in": "query", "name": "version", "type": "integer"}], "security": ["ApiKeyAuth"]}, "shopee-shop-info": {"bodyParam": null, "bodyRequired": false, "id": "shopee-shop-info", "method": "GET", "params": [{"description": "Shopee region: my, sg, id, th, vn, ph, tw, br, mx, co, cl (default my)", "enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string", "x-example": "my"}, {"description": "Numeric Shopee shop id", "in": "query", "name": "shop_id", "required": true, "type": "integer", "x-example": 52784309}], "path": "/shopee/shop-info", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string"}, {"in": "query", "name": "shop_id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "shopee-shops": {"bodyParam": null, "bodyRequired": false, "id": "shopee-shops", "method": "GET", "params": [{"description": "Shopee region: my, sg, id, th, vn, ph, tw, br, mx, co, cl (default my)", "enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string", "x-example": "my"}, {"description": "Shops to return (1-100, default 20)", "in": "query", "name": "limit", "type": "integer", "x-example": 20}, {"description": "Pagination offset (0-based)", "in": "query", "name": "offset", "type": "integer", "x-example": 0}], "path": "/shopee/shops", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "offset", "type": "integer"}], "security": ["ApiKeyAuth"]}, "shopee-suggest": {"bodyParam": null, "bodyRequired": false, "id": "shopee-suggest", "method": "GET", "params": [{"description": "Shopee region: my, sg, id, th, vn, ph, tw, br, mx, co, cl (default my)", "enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string", "x-example": "my"}, {"description": "Search keyword prefix", "in": "query", "name": "keyword", "required": true, "type": "string", "x-example": "head"}], "path": "/shopee/suggest", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string"}, {"in": "query", "name": "keyword", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}}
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
            'User-Agent: crawlora-shopee-php/0.1.0',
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

    public function banners(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shopee-banners", $params, $responseType);
    }
    public function categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shopee-categories", $params, $responseType);
    }
    public function category_detail(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shopee-category-detail", $params, $responseType);
    }
    public function flash_sale(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shopee-flash-sale", $params, $responseType);
    }
    public function footer(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shopee-footer", $params, $responseType);
    }
    public function home(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shopee-home", $params, $responseType);
    }
    public function home_categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shopee-home-categories", $params, $responseType);
    }
    public function location_filters(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shopee-location-filters", $params, $responseType);
    }
    public function mall_categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shopee-mall-categories", $params, $responseType);
    }
    public function prefills(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shopee-prefills", $params, $responseType);
    }
    public function search_filters(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shopee-search-filters", $params, $responseType);
    }
    public function search_hints(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shopee-search-hints", $params, $responseType);
    }
    public function shop_info(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shopee-shop-info", $params, $responseType);
    }
    public function shops(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shopee-shops", $params, $responseType);
    }
    public function suggest(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shopee-suggest", $params, $responseType);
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
