"""Typed Shopee client for the Crawlora hosted API."""

from .platform import ShopeeClient, AsyncShopeeClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = ShopeeClient
AsyncClient = AsyncShopeeClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Shopee'
PLATFORM = 'shopee'
CONTRACT_REVISION = 'sha256:53dcff2904046d0cd6dfe97b75ecac57e9d8ba27ef4aa011a282ef2db9c47cc9'

__all__ = [
    "ShopeeClient", "AsyncShopeeClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
