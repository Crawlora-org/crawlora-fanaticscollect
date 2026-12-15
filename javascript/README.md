# @crawlora-org/fanaticscollect — Fanatics Collect API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted Fanatics Collect API.
It exposes 15 API endpoints for collectible auctions and listings, sold items, and Instant Rips packs and releases through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticscollect-javascript-homepage). It does not run a browser or scrape Fanatics Collect locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by Fanatics Collect or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticscollect-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticscollect-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticscollect-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticscollect-javascript-pricing)

## Install

```sh
npm install @crawlora-org/fanaticscollect
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticscollect-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticscollect-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { FanaticsCollectClient } from "@crawlora-org/fanaticscollect";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new FanaticsCollectClient({ apiKey });
const result1 = await client.auctions({});
console.log(result1);
const result2 = await client.soldItems({ title: "aaron judge" });
console.log(result2);
```

The client also exports `Client` as an alias for `FanaticsCollectClient`. Operation
methods are available directly in camelCase and through the `fanaticscollect`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-fanaticscollect/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-fanaticscollect/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported Fanatics Collect API endpoints

This package exposes each route below as a direct method and through the `fanaticscollect` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-fanaticscollect/blob/main/docs/usage.md) for complete input details.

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

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
