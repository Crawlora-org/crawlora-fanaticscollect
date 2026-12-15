require "json"
require "net/http"
require "uri"

module Crawlora
  module Fanaticscollect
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
      {"fanaticscollect-auctions": {"bodyParam": null, "bodyRequired": false, "id": "fanaticscollect-auctions", "method": "GET", "params": [], "path": "/fanaticscollect/auctions", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "fanaticscollect-categories": {"bodyParam": null, "bodyRequired": false, "id": "fanaticscollect-categories", "method": "GET", "params": [], "path": "/fanaticscollect/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "fanaticscollect-instant-pack-release": {"bodyParam": null, "bodyRequired": false, "id": "fanaticscollect-instant-pack-release", "method": "GET", "params": [{"description": "Checklist UUID from Instant Pack releases", "in": "query", "name": "checklist_id", "required": true, "type": "string", "x-example": "abab8822-3131-4fb9-a535-49b9a1e7673a"}], "path": "/fanaticscollect/instant-packs/release", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "checklist_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "fanaticscollect-instant-pack-releases": {"bodyParam": null, "bodyRequired": false, "id": "fanaticscollect-instant-pack-releases", "method": "GET", "params": [], "path": "/fanaticscollect/instant-packs/releases", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "fanaticscollect-instant-rips-categories": {"bodyParam": null, "bodyRequired": false, "id": "fanaticscollect-instant-rips-categories", "method": "GET", "params": [], "path": "/fanaticscollect/instant-rips/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "fanaticscollect-instant-rips-pack-categories": {"bodyParam": null, "bodyRequired": false, "id": "fanaticscollect-instant-rips-pack-categories", "method": "GET", "params": [], "path": "/fanaticscollect/instant-rips/pack-categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "fanaticscollect-instant-rips-pack-checklist": {"bodyParam": null, "bodyRequired": false, "id": "fanaticscollect-instant-rips-pack-checklist", "method": "GET", "params": [{"description": "Checklist UUID from the Instant Rips pack catalog", "in": "query", "name": "checklist_id", "required": true, "type": "string", "x-example": "24863312-ea79-42d5-ae75-830b3adf75ee"}, {"description": "Optional checklist tier", "enum": ["BASE", "CHASE", "GRAIL"], "in": "query", "name": "tier", "type": "string", "x-example": "GRAIL"}, {"description": "Opaque next_cursor from the previous page", "in": "query", "name": "cursor", "type": "string"}], "path": "/fanaticscollect/instant-rips/pack-checklist", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "checklist_id", "required": true, "type": "string"}, {"enum": ["BASE", "CHASE", "GRAIL"], "in": "query", "name": "tier", "type": "string"}, {"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "fanaticscollect-instant-rips-packs": {"bodyParam": null, "bodyRequired": false, "id": "fanaticscollect-instant-rips-packs", "method": "GET", "params": [{"description": "Pack category UUID from pack category discovery", "in": "query", "name": "category_id", "required": true, "type": "string", "x-example": "7474adad-381b-442b-b82a-45425f666ce7"}], "path": "/fanaticscollect/instant-rips/packs", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "fanaticscollect-listing": {"bodyParam": null, "bodyRequired": false, "id": "fanaticscollect-listing", "method": "GET", "params": [{"description": "Listing UUID", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "1e389d12-6f23-11ed-9d8b-0a58a9feac02"}, {"description": "Listing type. Default: WEEKLY", "enum": ["WEEKLY", "PREMIER", "FIXED"], "in": "query", "name": "type", "type": "string"}], "path": "/fanaticscollect/listing/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [{"enum": ["WEEKLY", "PREMIER", "FIXED"], "in": "query", "name": "type", "type": "string"}], "security": ["ApiKeyAuth"]}, "fanaticscollect-newsroom": {"bodyParam": null, "bodyRequired": false, "id": "fanaticscollect-newsroom", "method": "GET", "params": [{"description": "1-based page number", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Category ID or hyphen-separated IDs", "in": "query", "name": "category", "type": "string", "x-example": "14-12"}, {"description": "Tag ID or hyphen-separated IDs", "in": "query", "name": "tags", "type": "string", "x-example": "57"}, {"description": "Publication sort order", "enum": ["newest", "oldest"], "in": "query", "name": "sort_by", "type": "string", "x-example": "newest"}], "path": "/fanaticscollect/newsroom", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "category", "type": "string"}, {"in": "query", "name": "tags", "type": "string"}, {"enum": ["newest", "oldest"], "in": "query", "name": "sort_by", "type": "string"}], "security": ["ApiKeyAuth"]}, "fanaticscollect-newsroom-filters": {"bodyParam": null, "bodyRequired": false, "id": "fanaticscollect-newsroom-filters", "method": "GET", "params": [], "path": "/fanaticscollect/newsroom/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "fanaticscollect-recently-ripped": {"bodyParam": null, "bodyRequired": false, "id": "fanaticscollect-recently-ripped", "method": "GET", "params": [{"description": "Pack checklist UUID from the pack catalog", "in": "query", "name": "checklist_id", "type": "string", "x-example": "24863312-ea79-42d5-ae75-830b3adf75ee"}], "path": "/fanaticscollect/instant-rips/recently-ripped", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "checklist_id", "type": "string"}], "security": ["ApiKeyAuth"]}, "fanaticscollect-search": {"bodyParam": null, "bodyRequired": false, "id": "fanaticscollect-search", "method": "GET", "params": [{"description": "Free-text search across title, brand, subject, and set", "in": "query", "name": "q", "type": "string", "x-example": "aaron judge"}, {"description": "Listing type. Omit to search all three.", "enum": ["WEEKLY", "PREMIER", "FIXED"], "in": "query", "name": "marketplace", "type": "string"}, {"description": "Top-level category", "enum": ["Sports Cards", "Trading Card Games", "Other", "Video Games", "Comics"], "in": "query", "name": "category_parent", "type": "string"}, {"description": "A parent > child category path (or just the child name), e.g. \\", "in": "query", "name": "sub_category", "type": "string"}, {"description": "Grading/authentication service", "enum": ["Ungraded", "CGC", "PSA", "BGS", "SGC", "Other Approved", "PSA/DNA", "CSG", "MBA", "PSA_DNA", "BVG", "OTHER_APPROVED", "BCCG", "WATA", "GAI", "VGA", "CBCS", "UDA", "CAC", "KSA", "PCGS"], "in": "query", "name": "grading_service", "type": "string"}, {"description": "Exact seller/shop name (case-insensitive). Not a fixed enum -- match a name from a prior Search result's certified_seller field.", "in": "query", "name": "certified_seller", "type": "string", "x-example": "Fanatics Collect"}, {"description": "Exact seller id (UUID) -- browse everything one seller has listed. Not a fixed enum; match a prior Search result's seller_id field.", "in": "query", "name": "seller_id", "type": "string", "x-example": "4216b44a-9696-4263-96c3-5f58eeb9a316"}, {"description": "Exact brand/subject facet value (case-insensitive), e.g. a player, character, or set name. Not a fixed enum; match a prior Search result's brand field.", "in": "query", "name": "brand", "type": "string", "x-example": "Michael Jordan"}, {"description": "Browse every lot in one specific weekly or premier auction event. Not a fixed enum; copy the exact value from a prior Search result's auction_urn field. Only WEEKLY/PREMIER listings carry one.", "in": "query", "name": "auction_urn", "type": "string", "x-example": "WEEKLY:fb70389e-1c67-11f1-90df-0ab83224f98f"}, {"description": "Listing status. Default LIVE.", "enum": ["LIVE", "SOLD", "ALL"], "in": "query", "name": "status", "type": "string"}, {"description": "Filter for listings the seller accepts offers on", "in": "query", "name": "allow_offers", "type": "boolean"}, {"description": "Filter for listings with at least one active offer pending", "in": "query", "name": "has_offers", "type": "boolean"}, {"description": "Filter for listings Fanatics Collect itself flags as a great price vs. guide value", "in": "query", "name": "great_price", "type": "boolean"}, {"description": "Minimum current price/bid, inclusive", "in": "query", "name": "min_price", "type": "number"}, {"description": "Maximum current price/bid, inclusive", "in": "query", "name": "max_price", "type": "number"}, {"description": "Minimum card/item year, inclusive", "in": "query", "name": "min_year", "type": "integer"}, {"description": "Maximum card/item year, inclusive", "in": "query", "name": "max_year", "type": "integer"}, {"description": "Minimum numeric grade, inclusive", "in": "query", "name": "min_grade", "type": "number"}, {"description": "Maximum numeric grade, inclusive", "in": "query", "name": "max_grade", "type": "number"}, {"description": "Result order. Default best_value.", "enum": ["recommended", "recently_added", "best_deals", "lot_number", "lowest_price", "highest_price", "best_value", "earliest_year", "latest_year", "earliest_sale_date", "latest_sale_date"], "in": "query", "name": "sort", "type": "string"}, {"description": "1-based page number, default 1", "in": "query", "name": "page", "type": "integer"}, {"description": "Results per page, default 24, max 100", "in": "query", "name": "per_page", "type": "integer"}], "path": "/fanaticscollect/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"enum": ["WEEKLY", "PREMIER", "FIXED"], "in": "query", "name": "marketplace", "type": "string"}, {"enum": ["Sports Cards", "Trading Card Games", "Other", "Video Games", "Comics"], "in": "query", "name": "category_parent", "type": "string"}, {"in": "query", "name": "sub_category", "type": "string"}, {"enum": ["Ungraded", "CGC", "PSA", "BGS", "SGC", "Other Approved", "PSA/DNA", "CSG", "MBA", "PSA_DNA", "BVG", "OTHER_APPROVED", "BCCG", "WATA", "GAI", "VGA", "CBCS", "UDA", "CAC", "KSA", "PCGS"], "in": "query", "name": "grading_service", "type": "string"}, {"in": "query", "name": "certified_seller", "type": "string"}, {"in": "query", "name": "seller_id", "type": "string"}, {"in": "query", "name": "brand", "type": "string"}, {"in": "query", "name": "auction_urn", "type": "string"}, {"enum": ["LIVE", "SOLD", "ALL"], "in": "query", "name": "status", "type": "string"}, {"in": "query", "name": "allow_offers", "type": "boolean"}, {"in": "query", "name": "has_offers", "type": "boolean"}, {"in": "query", "name": "great_price", "type": "boolean"}, {"in": "query", "name": "min_price", "type": "number"}, {"in": "query", "name": "max_price", "type": "number"}, {"in": "query", "name": "min_year", "type": "integer"}, {"in": "query", "name": "max_year", "type": "integer"}, {"in": "query", "name": "min_grade", "type": "number"}, {"in": "query", "name": "max_grade", "type": "number"}, {"enum": ["recommended", "recently_added", "best_deals", "lot_number", "lowest_price", "highest_price", "best_value", "earliest_year", "latest_year", "earliest_sale_date", "latest_sale_date"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "fanaticscollect-sold-items": {"bodyParam": null, "bodyRequired": false, "id": "fanaticscollect-sold-items", "method": "GET", "params": [{"description": "Free-text search across item title", "in": "query", "name": "title", "type": "string", "x-example": "aaron judge"}, {"description": "Item category", "enum": ["Trading Cards", "Baseball", "Basketball", "Football", "Hockey", "Golf", "Boxing & MMA", "Soccer", "Tennis", "Racing", "Misc Sports", "Non-Sport", "Yu-Gi-Oh!", "Magic The Gathering", "Pokémon", "Collectible Card Games", "Miscellaneous", "Memorabilia", "Photos", "Comics", "Tickets", "Coins", "Video Games"], "in": "query", "name": "category", "type": "string"}, {"description": "Grading/authentication service, including ungraded for raw items", "enum": ["PSA", "SGC", "BGS", "BVG", "BCCG", "CGC", "CSG", "ungraded"], "in": "query", "name": "grading_service", "type": "string"}, {"description": "Eye-appeal grade", "enum": ["Eye Appeal - A", "Eye Appeal - E", "Eye Appeal - S"], "in": "query", "name": "eye_appeal_grade", "type": "string"}, {"description": "Minimum card/item year, inclusive", "in": "query", "name": "min_year", "type": "integer"}, {"description": "Maximum card/item year, inclusive", "in": "query", "name": "max_year", "type": "integer"}, {"description": "Minimum sold price, inclusive", "in": "query", "name": "min_price", "type": "number"}, {"description": "Maximum sold price, inclusive", "in": "query", "name": "max_price", "type": "number"}, {"description": "Result order. Default sold_date_desc.", "enum": ["sold_date_desc", "highest_price", "lowest_price"], "in": "query", "name": "sort", "type": "string"}, {"description": "1-based page number, default 1", "in": "query", "name": "page", "type": "integer"}, {"description": "Results per page, default 20, max 50; larger values are lowered to 50", "in": "query", "name": "per_page", "type": "integer"}], "path": "/fanaticscollect/sold-items", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "title", "type": "string"}, {"enum": ["Trading Cards", "Baseball", "Basketball", "Football", "Hockey", "Golf", "Boxing & MMA", "Soccer", "Tennis", "Racing", "Misc Sports", "Non-Sport", "Yu-Gi-Oh!", "Magic The Gathering", "Pokémon", "Collectible Card Games", "Miscellaneous", "Memorabilia", "Photos", "Comics", "Tickets", "Coins", "Video Games"], "in": "query", "name": "category", "type": "string"}, {"enum": ["PSA", "SGC", "BGS", "BVG", "BCCG", "CGC", "CSG", "ungraded"], "in": "query", "name": "grading_service", "type": "string"}, {"enum": ["Eye Appeal - A", "Eye Appeal - E", "Eye Appeal - S"], "in": "query", "name": "eye_appeal_grade", "type": "string"}, {"in": "query", "name": "min_year", "type": "integer"}, {"in": "query", "name": "max_year", "type": "integer"}, {"in": "query", "name": "min_price", "type": "number"}, {"in": "query", "name": "max_price", "type": "number"}, {"enum": ["sold_date_desc", "highest_price", "lowest_price"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "fanaticscollect-trending-searches": {"bodyParam": null, "bodyRequired": false, "id": "fanaticscollect-trending-searches", "method": "GET", "params": [{"description": "Number of terms to return, 1-50, default 8", "in": "query", "name": "limit", "type": "integer", "x-example": 8}], "path": "/fanaticscollect/trending-searches", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["fanaticscollect-auctions", "fanaticscollect-categories", "fanaticscollect-instant-pack-release", "fanaticscollect-instant-pack-releases", "fanaticscollect-instant-rips-categories", "fanaticscollect-instant-rips-pack-categories", "fanaticscollect-instant-rips-pack-checklist", "fanaticscollect-instant-rips-packs", "fanaticscollect-listing", "fanaticscollect-newsroom", "fanaticscollect-newsroom-filters", "fanaticscollect-recently-ripped", "fanaticscollect-search", "fanaticscollect-sold-items", "fanaticscollect-trending-searches"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-fanaticscollect-ruby/0.1.0", transport: nil)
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

            define_method('auctions') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('fanaticscollect-auctions', params, response_type: response_type)
      end
      define_method('categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('fanaticscollect-categories', params, response_type: response_type)
      end
      define_method('instant_pack_release') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('fanaticscollect-instant-pack-release', params, response_type: response_type)
      end
      define_method('instant_pack_releases') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('fanaticscollect-instant-pack-releases', params, response_type: response_type)
      end
      define_method('instant_rips_categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('fanaticscollect-instant-rips-categories', params, response_type: response_type)
      end
      define_method('instant_rips_pack_categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('fanaticscollect-instant-rips-pack-categories', params, response_type: response_type)
      end
      define_method('instant_rips_pack_checklist') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('fanaticscollect-instant-rips-pack-checklist', params, response_type: response_type)
      end
      define_method('instant_rips_packs') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('fanaticscollect-instant-rips-packs', params, response_type: response_type)
      end
      define_method('recently_ripped') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('fanaticscollect-recently-ripped', params, response_type: response_type)
      end
      define_method('listing') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('fanaticscollect-listing', params, response_type: response_type)
      end
      define_method('newsroom') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('fanaticscollect-newsroom', params, response_type: response_type)
      end
      define_method('newsroom_filters') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('fanaticscollect-newsroom-filters', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('fanaticscollect-search', params, response_type: response_type)
      end
      define_method('sold_items') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('fanaticscollect-sold-items', params, response_type: response_type)
      end
      define_method('trending_searches') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('fanaticscollect-trending-searches', params, response_type: response_type)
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
