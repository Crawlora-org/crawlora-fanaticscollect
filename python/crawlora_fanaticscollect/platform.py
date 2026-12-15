"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class FanaticsCollectClient(CrawloraClient):
    """Synchronous Fanatics Collect API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-fanaticscollect-python/0.1.0')
        super().__init__(*args, **kwargs)

    def auctions(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('fanaticscollect-auctions', params, response_type=response_type, timeout=timeout, headers=headers)

    def categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('fanaticscollect-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    def instant_pack_release(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('fanaticscollect-instant-pack-release', params, response_type=response_type, timeout=timeout, headers=headers)

    def instant_pack_releases(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('fanaticscollect-instant-pack-releases', params, response_type=response_type, timeout=timeout, headers=headers)

    def instant_rips_categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('fanaticscollect-instant-rips-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    def instant_rips_pack_categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('fanaticscollect-instant-rips-pack-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    def instant_rips_pack_checklist(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('fanaticscollect-instant-rips-pack-checklist', params, response_type=response_type, timeout=timeout, headers=headers)

    def instant_rips_packs(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('fanaticscollect-instant-rips-packs', params, response_type=response_type, timeout=timeout, headers=headers)

    def recently_ripped(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('fanaticscollect-recently-ripped', params, response_type=response_type, timeout=timeout, headers=headers)

    def listing(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('fanaticscollect-listing', params, response_type=response_type, timeout=timeout, headers=headers)

    def newsroom(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('fanaticscollect-newsroom', params, response_type=response_type, timeout=timeout, headers=headers)

    def newsroom_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('fanaticscollect-newsroom-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('fanaticscollect-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def sold_items(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('fanaticscollect-sold-items', params, response_type=response_type, timeout=timeout, headers=headers)

    def trending_searches(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('fanaticscollect-trending-searches', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncFanaticsCollectClient(AsyncCrawloraClient):
    """Asynchronous Fanatics Collect API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-fanaticscollect-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def auctions(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('fanaticscollect-auctions', params, response_type=response_type, timeout=timeout, headers=headers)

    async def categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('fanaticscollect-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    async def instant_pack_release(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('fanaticscollect-instant-pack-release', params, response_type=response_type, timeout=timeout, headers=headers)

    async def instant_pack_releases(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('fanaticscollect-instant-pack-releases', params, response_type=response_type, timeout=timeout, headers=headers)

    async def instant_rips_categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('fanaticscollect-instant-rips-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    async def instant_rips_pack_categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('fanaticscollect-instant-rips-pack-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    async def instant_rips_pack_checklist(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('fanaticscollect-instant-rips-pack-checklist', params, response_type=response_type, timeout=timeout, headers=headers)

    async def instant_rips_packs(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('fanaticscollect-instant-rips-packs', params, response_type=response_type, timeout=timeout, headers=headers)

    async def recently_ripped(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('fanaticscollect-recently-ripped', params, response_type=response_type, timeout=timeout, headers=headers)

    async def listing(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('fanaticscollect-listing', params, response_type=response_type, timeout=timeout, headers=headers)

    async def newsroom(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('fanaticscollect-newsroom', params, response_type=response_type, timeout=timeout, headers=headers)

    async def newsroom_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('fanaticscollect-newsroom-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    async def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('fanaticscollect-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def sold_items(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('fanaticscollect-sold-items', params, response_type=response_type, timeout=timeout, headers=headers)

    async def trending_searches(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('fanaticscollect-trending-searches', params, response_type=response_type, timeout=timeout, headers=headers)
