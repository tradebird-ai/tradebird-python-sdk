"""A client library for accessing Tradebird environments and managed models"""

from .client import AuthenticatedClient, Client

__all__ = (
    "AuthenticatedClient",
    "Client",
)
