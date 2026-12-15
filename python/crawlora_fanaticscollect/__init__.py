"""Typed Fanatics Collect client for the Crawlora hosted API."""

from .platform import FanaticsCollectClient, AsyncFanaticsCollectClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = FanaticsCollectClient
AsyncClient = AsyncFanaticsCollectClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Fanatics Collect'
PLATFORM = 'fanaticscollect'
CONTRACT_REVISION = 'sha256:60a7dd76be784fb95e94963cd283a050ac5addda06fea1dacf87040cdc0b078c'

__all__ = [
    "FanaticsCollectClient", "AsyncFanaticsCollectClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
