# Crawlora Fanatics Collect API client for Ruby (`crawlora-fanaticscollect`)

This Ruby gem calls Crawlora's hosted Fanatics Collect API at `https://api.crawlora.net/api/v1`. It exposes 15 endpoints covering collectible auctions and listings, sold items, and Instant Rips packs and releases; it does not call or scrape Fanatics Collect directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticscollect-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticscollect-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticscollect-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticscollect-ruby-pricing)

## Install

```ruby
gem "crawlora-fanaticscollect"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticscollect-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticscollect-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/fanaticscollect"

client = Crawlora::Fanaticscollect::Client.new
result = client.request("fanaticscollect-auctions", JSON.parse("{}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 15 API operations.

```ruby
client = Crawlora::Fanaticscollect::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Fanatics Collect API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-fanaticscollect/blob/main/docs/usage.md) includes parameter and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/fanaticscollect/auctions` | `fanaticscollect-auctions` | List Fanatics Collect auction events |
| `GET` | `/fanaticscollect/categories` | `fanaticscollect-categories` | List Fanatics Collect search filter values |
| `GET` | `/fanaticscollect/instant-packs/release` | `fanaticscollect-instant-pack-release` | Fanatics Collect Topps Instant Pack release details |
| `GET` | `/fanaticscollect/instant-packs/releases` | `fanaticscollect-instant-pack-releases` | Fanatics Collect Topps Instant Packs releases |
| `GET` | `/fanaticscollect/instant-rips/categories` | `fanaticscollect-instant-rips-categories` | Get Fanatics Collect Instant Rips categories |
| `GET` | `/fanaticscollect/instant-rips/pack-categories` | `fanaticscollect-instant-rips-pack-categories` | Fanatics Collect Instant Rips pack categories |
| `GET` | `/fanaticscollect/instant-rips/pack-checklist` | `fanaticscollect-instant-rips-pack-checklist` | Fanatics Collect Instant Rips card checklist |
| `GET` | `/fanaticscollect/instant-rips/packs` | `fanaticscollect-instant-rips-packs` | Fanatics Collect Instant Rips packs by category |
| `GET` | `/fanaticscollect/instant-rips/recently-ripped` | `fanaticscollect-recently-ripped` | Fanatics Collect Recently Ripped cards |
| `GET` | `/fanaticscollect/listing/{id}` | `fanaticscollect-listing` | Get Fanatics Collect listing detail |
| `GET` | `/fanaticscollect/newsroom` | `fanaticscollect-newsroom` | Fanatics Collect newsroom article metadata |
| `GET` | `/fanaticscollect/newsroom/filters` | `fanaticscollect-newsroom-filters` | Fanatics Collect newsroom filter discovery |
| `GET` | `/fanaticscollect/search` | `fanaticscollect-search` | Search Fanatics Collect listings |
| `GET` | `/fanaticscollect/sold-items` | `fanaticscollect-sold-items` | Search Fanatics Collect sold items |
| `GET` | `/fanaticscollect/trending-searches` | `fanaticscollect-trending-searches` | Get Fanatics Collect trending search terms |

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticscollect-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticscollect-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-fanaticscollect) for account setup, the API operation reference, and release history.
