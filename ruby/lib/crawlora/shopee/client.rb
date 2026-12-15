require "json"
require "net/http"
require "uri"

module Crawlora
  module Shopee
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"shopee-banners": {"bodyParam": null, "bodyRequired": false, "id": "shopee-banners", "method": "GET", "params": [{"description": "Shopee region: my, sg, id, th, vn, ph, tw, br, mx, co, cl (default my)", "enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string", "x-example": "my"}, {"description": "Banner slot: HOME_CAROUSEL_01, HOME_SKINNY_01, HOME_NUZ_CAROUSEL_01, HOME_FLOATING, HOME_POPUP_01, HOME_MALL_01 (default HOME_CAROUSEL_01)", "enum": ["HOME_CAROUSEL_01", "HOME_SKINNY_01", "HOME_NUZ_CAROUSEL_01", "HOME_FLOATING", "HOME_POPUP_01", "HOME_MALL_01"], "in": "query", "name": "slot", "type": "string", "x-example": "HOME_CAROUSEL_01"}, {"description": "Raw PC-<CC>-<SLOT> space key override", "in": "query", "name": "space_key", "type": "string", "x-example": "PC-MY-HOME_CAROUSEL_01"}], "path": "/shopee/banners", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string"}, {"enum": ["HOME_CAROUSEL_01", "HOME_SKINNY_01", "HOME_NUZ_CAROUSEL_01", "HOME_FLOATING", "HOME_POPUP_01", "HOME_MALL_01"], "in": "query", "name": "slot", "type": "string"}, {"in": "query", "name": "space_key", "type": "string"}], "security": ["ApiKeyAuth"]}, "shopee-categories": {"bodyParam": null, "bodyRequired": false, "id": "shopee-categories", "method": "GET", "params": [{"description": "Shopee region: my, sg, id, th, vn, ph, tw, br, mx, co, cl (default my)", "enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string", "x-example": "my"}], "path": "/shopee/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string"}], "security": ["ApiKeyAuth"]}, "shopee-category-detail": {"bodyParam": null, "bodyRequired": false, "id": "shopee-category-detail", "method": "GET", "params": [{"description": "Shopee region: my, sg, id, th, vn, ph, tw, br, mx, co, cl (default my)", "enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string", "x-example": "my"}, {"description": "Comma-separated category ids (max 20)", "in": "query", "name": "catids", "required": true, "type": "string", "x-example": "11000979,11000993"}], "path": "/shopee/category-detail", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string"}, {"in": "query", "name": "catids", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "shopee-flash-sale": {"bodyParam": null, "bodyRequired": false, "id": "shopee-flash-sale", "method": "GET", "params": [{"description": "Shopee region: my, sg, id, th, vn, ph, tw, br, mx, co, cl (default my)", "enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string", "x-example": "my"}, {"description": "Cards to return (1-60, default 20)", "in": "query", "name": "limit", "type": "integer", "x-example": 20}, {"description": "Pagination offset (0-based)", "in": "query", "name": "offset", "type": "integer", "x-example": 0}], "path": "/shopee/flash-sale", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "offset", "type": "integer"}], "security": ["ApiKeyAuth"]}, "shopee-footer": {"bodyParam": null, "bodyRequired": false, "id": "shopee-footer", "method": "GET", "params": [{"description": "Shopee region: my, sg, id, th, vn, ph, tw, br, mx, co, cl (default my)", "enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string", "x-example": "my"}], "path": "/shopee/footer", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string"}], "security": ["ApiKeyAuth"]}, "shopee-home": {"bodyParam": null, "bodyRequired": false, "id": "shopee-home", "method": "GET", "params": [{"description": "Shopee region: my, sg, id, th, vn, ph, tw, br, mx, co, cl (default my)", "enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string", "x-example": "my"}], "path": "/shopee/home", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string"}], "security": ["ApiKeyAuth"]}, "shopee-home-categories": {"bodyParam": null, "bodyRequired": false, "id": "shopee-home-categories", "method": "GET", "params": [{"description": "Shopee region: my, sg, id, th, vn, ph, tw, br, mx, co, cl (default my)", "enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string", "x-example": "my"}], "path": "/shopee/home-categories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string"}], "security": ["ApiKeyAuth"]}, "shopee-location-filters": {"bodyParam": null, "bodyRequired": false, "id": "shopee-location-filters", "method": "GET", "params": [{"description": "Shopee region: my, sg, id, th, vn, ph, tw, br, mx, co, cl (default my)", "enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string", "x-example": "my"}], "path": "/shopee/location-filters", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string"}], "security": ["ApiKeyAuth"]}, "shopee-mall-categories": {"bodyParam": null, "bodyRequired": false, "id": "shopee-mall-categories", "method": "GET", "params": [{"description": "Shopee region: my, sg, id, th, vn, ph, tw, br, mx, co, cl (default my)", "enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string", "x-example": "my"}], "path": "/shopee/mall-categories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string"}], "security": ["ApiKeyAuth"]}, "shopee-prefills": {"bodyParam": null, "bodyRequired": false, "id": "shopee-prefills", "method": "GET", "params": [{"description": "Shopee region: my, sg, id, th, vn, ph, tw, br, mx, co, cl (default my)", "enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string", "x-example": "my"}], "path": "/shopee/prefills", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string"}], "security": ["ApiKeyAuth"]}, "shopee-search-filters": {"bodyParam": null, "bodyRequired": false, "id": "shopee-search-filters", "method": "GET", "params": [{"description": "Shopee region: my, sg, id, th, vn, ph, tw, br, mx, co, cl (default my)", "enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string", "x-example": "my"}, {"description": "Keyword context (keyword or category is required)", "in": "query", "name": "keyword", "type": "string", "x-example": "headphones"}, {"description": "Category context (keyword or category is required)", "in": "query", "name": "category", "type": "string", "x-example": "11000979"}], "path": "/shopee/search-filters", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string"}, {"in": "query", "name": "keyword", "type": "string"}, {"in": "query", "name": "category", "type": "string"}], "security": ["ApiKeyAuth"]}, "shopee-search-hints": {"bodyParam": null, "bodyRequired": false, "id": "shopee-search-hints", "method": "GET", "params": [{"description": "Shopee region: my, sg, id, th, vn, ph, tw, br, mx, co, cl (default my)", "enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string", "x-example": "my"}, {"description": "Keyword prefix", "in": "query", "name": "keyword", "required": true, "type": "string", "x-example": "phone"}, {"description": "Hint protocol version: 1 or 2 (default 2)", "in": "query", "name": "version", "type": "integer", "x-example": 2}], "path": "/shopee/search-hints", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string"}, {"in": "query", "name": "keyword", "required": true, "type": "string"}, {"in": "query", "name": "version", "type": "integer"}], "security": ["ApiKeyAuth"]}, "shopee-shop-info": {"bodyParam": null, "bodyRequired": false, "id": "shopee-shop-info", "method": "GET", "params": [{"description": "Shopee region: my, sg, id, th, vn, ph, tw, br, mx, co, cl (default my)", "enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string", "x-example": "my"}, {"description": "Numeric Shopee shop id", "in": "query", "name": "shop_id", "required": true, "type": "integer", "x-example": 52784309}], "path": "/shopee/shop-info", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string"}, {"in": "query", "name": "shop_id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "shopee-shops": {"bodyParam": null, "bodyRequired": false, "id": "shopee-shops", "method": "GET", "params": [{"description": "Shopee region: my, sg, id, th, vn, ph, tw, br, mx, co, cl (default my)", "enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string", "x-example": "my"}, {"description": "Shops to return (1-100, default 20)", "in": "query", "name": "limit", "type": "integer", "x-example": 20}, {"description": "Pagination offset (0-based)", "in": "query", "name": "offset", "type": "integer", "x-example": 0}], "path": "/shopee/shops", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "offset", "type": "integer"}], "security": ["ApiKeyAuth"]}, "shopee-suggest": {"bodyParam": null, "bodyRequired": false, "id": "shopee-suggest", "method": "GET", "params": [{"description": "Shopee region: my, sg, id, th, vn, ph, tw, br, mx, co, cl (default my)", "enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string", "x-example": "my"}, {"description": "Search keyword prefix", "in": "query", "name": "keyword", "required": true, "type": "string", "x-example": "head"}], "path": "/shopee/suggest", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["my", "sg", "id", "th", "vn", "ph", "tw", "br", "mx", "co", "cl"], "in": "query", "name": "region", "type": "string"}, {"in": "query", "name": "keyword", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["shopee-banners", "shopee-categories", "shopee-category-detail", "shopee-flash-sale", "shopee-footer", "shopee-home", "shopee-home-categories", "shopee-location-filters", "shopee-mall-categories", "shopee-prefills", "shopee-search-filters", "shopee-search-hints", "shopee-shop-info", "shopee-shops", "shopee-suggest"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-shopee-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('banners') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shopee-banners', params, response_type: response_type)
      end
      define_method('categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shopee-categories', params, response_type: response_type)
      end
      define_method('category_detail') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shopee-category-detail', params, response_type: response_type)
      end
      define_method('flash_sale') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shopee-flash-sale', params, response_type: response_type)
      end
      define_method('footer') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shopee-footer', params, response_type: response_type)
      end
      define_method('home') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shopee-home', params, response_type: response_type)
      end
      define_method('home_categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shopee-home-categories', params, response_type: response_type)
      end
      define_method('location_filters') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shopee-location-filters', params, response_type: response_type)
      end
      define_method('mall_categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shopee-mall-categories', params, response_type: response_type)
      end
      define_method('prefills') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shopee-prefills', params, response_type: response_type)
      end
      define_method('search_filters') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shopee-search-filters', params, response_type: response_type)
      end
      define_method('search_hints') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shopee-search-hints', params, response_type: response_type)
      end
      define_method('shop_info') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shopee-shop-info', params, response_type: response_type)
      end
      define_method('shops') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shopee-shops', params, response_type: response_type)
      end
      define_method('suggest') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shopee-suggest', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
