# Crawlora Fanatics Collect API client for PHP (`crawlora/fanaticscollect`)

This PHP package calls Crawlora's hosted Fanatics Collect API at `https://api.crawlora.net/api/v1`. It exposes 15 endpoints covering collectible auctions and listings, sold items, and Instant Rips packs and releases. It does not call or scrape Fanatics Collect directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticscollect-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticscollect-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticscollect-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticscollect-php-pricing)

## Install

```sh
composer require crawlora/fanaticscollect
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticscollect-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticscollect-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Fanaticscollect\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("fanaticscollect-auctions", []);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 15 API operations.

## Supported Fanatics Collect API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-fanaticscollect/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticscollect-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticscollect-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-fanaticscollect). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-fanaticscollect/blob/main/docs/usage.md).
