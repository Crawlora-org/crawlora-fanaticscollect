# crawlora-fanaticscollect — Fanatics Collect API client for Python

Python client for Crawlora's hosted Fanatics Collect API. It exposes 15 API endpoints covering collectible auctions and listings, sold items, and Instant Rips packs and releases. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticscollect-python-homepage); the package does not run a browser or scrape
Fanatics Collect locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Fanatics Collect or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticscollect-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticscollect-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticscollect-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticscollect-python-pricing)

## Install

```sh
python -m pip install crawlora-fanaticscollect
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticscollect-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticscollect-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_fanaticscollect import FanaticsCollectClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with FanaticsCollectClient(api_key=api_key) as client:
    result_1 = client.auctions()
    print(result_1)
    result_2 = client.sold_items(title='aaron judge')
    print(result_2)
```

The package also exports `Client` as an alias for `FanaticsCollectClient`. Operation
methods are available directly in snake_case and through the `fanaticscollect`
group. The async package client is `AsyncFanaticsCollectClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-fanaticscollect/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-fanaticscollect/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_fanaticscollect import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.auctions()
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-fanaticscollect/blob/main/examples/python.py) for a complete usage example.

## Supported Fanatics Collect API endpoints

This package exposes every route below through direct snake_case methods and the `fanaticscollect` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-fanaticscollect/blob/main/docs/usage.md) for complete input details.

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

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
