# Fanatics Collect clients for Crawlora

Official Crawlora client packages for the hosted Fanatics Collect API. Access 15 API endpoints covering collectible auctions and listings, sold items, and Instant Rips packs and releases from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Fanatics Collect locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Fanatics Collect or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticscollect-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticscollect-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticscollect-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticscollect-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/fanaticscollect`](javascript/README.md)
- Python: [`crawlora-fanaticscollect`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-fanaticscollect`](go.mod)
- Ruby: [`crawlora-fanaticscollect`](ruby/README.md)
- Java: [`net.crawlora:crawlora-fanaticscollect:0.1.0`](java/README.md)
- PHP: [`crawlora/fanaticscollect`](php/README.md)
- Rust: [`crawlora-fanaticscollect`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticscollect-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticscollect-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticscollect-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 15 selected public Fanatics Collect API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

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

## License

MIT. See [LICENSE](LICENSE).
