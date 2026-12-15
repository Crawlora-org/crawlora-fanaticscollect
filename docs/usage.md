# Fanatics Collect API endpoint reference and client usage

This reference lists all 15 public Fanatics Collect API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/fanaticscollect`, `crawlora-fanaticscollect`, and `crawlora-fanaticscollect` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Fanatics Collect locally; Crawlora is independent from and not endorsed by Fanatics Collect or its owners.

The package tracks the public API contract revision `sha256:60a7dd76be784fb95e94963cd283a050ac5addda06fea1dacf87040cdc0b078c` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `fanaticscollect`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `auctions` | `auctions` | `fanaticscollect.auctions` | `GET /fanaticscollect/auctions` | — | List Fanatics Collect auction events |
| `categories` | `categories` | `fanaticscollect.categories` | `GET /fanaticscollect/categories` | — | List Fanatics Collect search filter values |
| `instantPackRelease` | `instant_pack_release` | `fanaticscollect.instant_pack_release` | `GET /fanaticscollect/instant-packs/release` | `checklist_id` (query, required) | Fanatics Collect Topps Instant Pack release details |
| `instantPackReleases` | `instant_pack_releases` | `fanaticscollect.instant_pack_releases` | `GET /fanaticscollect/instant-packs/releases` | — | Fanatics Collect Topps Instant Packs releases |
| `instantRipsCategories` | `instant_rips_categories` | `fanaticscollect.instant_rips_categories` | `GET /fanaticscollect/instant-rips/categories` | — | Get Fanatics Collect Instant Rips categories |
| `instantRipsPackCategories` | `instant_rips_pack_categories` | `fanaticscollect.instant_rips_pack_categories` | `GET /fanaticscollect/instant-rips/pack-categories` | — | Fanatics Collect Instant Rips pack categories |
| `instantRipsPackChecklist` | `instant_rips_pack_checklist` | `fanaticscollect.instant_rips_pack_checklist` | `GET /fanaticscollect/instant-rips/pack-checklist` | `checklist_id` (query, required), `tier` (query, optional; values: `BASE`, `CHASE`, `GRAIL`), `cursor` (query, optional) | Fanatics Collect Instant Rips card checklist |
| `instantRipsPacks` | `instant_rips_packs` | `fanaticscollect.instant_rips_packs` | `GET /fanaticscollect/instant-rips/packs` | `category_id` (query, required) | Fanatics Collect Instant Rips packs by category |
| `listing` | `listing` | `fanaticscollect.listing` | `GET /fanaticscollect/listing/{id}` | `id` (path, required), `type` (query, optional; values: `WEEKLY`, `PREMIER`, `FIXED`) | Get Fanatics Collect listing detail |
| `newsroom` | `newsroom` | `fanaticscollect.newsroom` | `GET /fanaticscollect/newsroom` | `page` (query, optional), `category` (query, optional), `tags` (query, optional), `sort_by` (query, optional; values: `newest`, `oldest`) | Fanatics Collect newsroom article metadata |
| `newsroomFilters` | `newsroom_filters` | `fanaticscollect.newsroom_filters` | `GET /fanaticscollect/newsroom/filters` | — | Fanatics Collect newsroom filter discovery |
| `recentlyRipped` | `recently_ripped` | `fanaticscollect.recently_ripped` | `GET /fanaticscollect/instant-rips/recently-ripped` | `checklist_id` (query, optional) | Fanatics Collect Recently Ripped cards |
| `search` | `search` | `fanaticscollect.search` | `GET /fanaticscollect/search` | `q` (query, optional), `marketplace` (query, optional; values: `WEEKLY`, `PREMIER`, `FIXED`), `category_parent` (query, optional; values: `Sports Cards`, `Trading Card Games`, `Other`, `Video Games`, `Comics`), `sub_category` (query, optional), `grading_service` (query, optional; values: `Ungraded`, `CGC`, `PSA`, `BGS`, `SGC`, `Other Approved`, `PSA/DNA`, `CSG`, `MBA`, `PSA_DNA`, `BVG`, `OTHER_APPROVED`, `BCCG`, `WATA`, `GAI`, `VGA`, `CBCS`, `UDA`, `CAC`, `KSA`, `PCGS`), `certified_seller` (query, optional), `seller_id` (query, optional), `brand` (query, optional), `auction_urn` (query, optional), `status` (query, optional; values: `LIVE`, `SOLD`, `ALL`), `allow_offers` (query, optional), `has_offers` (query, optional), `great_price` (query, optional), `min_price` (query, optional), `max_price` (query, optional), `min_year` (query, optional), `max_year` (query, optional), `min_grade` (query, optional), `max_grade` (query, optional), `sort` (query, optional; values: `recommended`, `recently_added`, `best_deals`, `lot_number`, `lowest_price`, `highest_price`, `best_value`, `earliest_year`, `latest_year`, `earliest_sale_date`, `latest_sale_date`), `page` (query, optional), `per_page` (query, optional) | Search Fanatics Collect listings |
| `soldItems` | `sold_items` | `fanaticscollect.sold_items` | `GET /fanaticscollect/sold-items` | `title` (query, optional), `category` (query, optional; values: `Trading Cards`, `Baseball`, `Basketball`, `Football`, `Hockey`, `Golf`, `Boxing & MMA`, `Soccer`, `Tennis`, `Racing`, `Misc Sports`, `Non-Sport`, `Yu-Gi-Oh!`, `Magic The Gathering`, `Pokémon`, `Collectible Card Games`, `Miscellaneous`, `Memorabilia`, `Photos`, `Comics`, `Tickets`, `Coins`, `Video Games`), `grading_service` (query, optional; values: `PSA`, `SGC`, `BGS`, `BVG`, `BCCG`, `CGC`, `CSG`, `ungraded`), `eye_appeal_grade` (query, optional; values: `Eye Appeal - A`, `Eye Appeal - E`, `Eye Appeal - S`), `min_year` (query, optional), `max_year` (query, optional), `min_price` (query, optional), `max_price` (query, optional), `sort` (query, optional; values: `sold_date_desc`, `highest_price`, `lowest_price`), `page` (query, optional), `per_page` (query, optional) | Search Fanatics Collect sold items |
| `trendingSearches` | `trending_searches` | `fanaticscollect.trending_searches` | `GET /fanaticscollect/trending-searches` | `limit` (query, optional) | Get Fanatics Collect trending search terms |

## Client forms

- JavaScript: import `FanaticsCollectClient` (also exported as `Client`) from `@crawlora-org/fanaticscollect`; use `new FanaticsCollectClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `FanaticsCollectClient` (also exported as `Client`) from `crawlora_fanaticscollect`; use `with FanaticsCollectClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncFanaticsCollectClient`, used with `async with` and `await`.
- Rust: add `crawlora-fanaticscollect` with Cargo; import `Client` and the generated operation parameter struct, then call `client.fanaticscollect.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-fanaticscollect/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
