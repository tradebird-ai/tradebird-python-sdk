"""Anonymous clients for published marketplace projections and verified requests."""

from __future__ import annotations

from types import TracebackType
from typing import Self

import httpx

from ._transport import check_async_response, check_response, validate_url
from .generated.access.client import Client as AccessTransport
from .generated.discovery.client import Client as DiscoveryTransport
from .generated.network.client import Client as NetworkTransport
from .resources.operations_discovery_gen import AsyncDiscoveryOperations, DiscoveryOperations
from .resources.operations_network_gen import AsyncNetworkOperations, NetworkOperations
from .resources.public_files import AsyncPublicFiles, PublicFiles
from .resources.receipts import AsyncReceipts, Receipts


def public_response(response: httpx.Response) -> None:
    if response.status_code != 302:
        check_response(response)


async def async_public_response(response: httpx.Response) -> None:
    if response.status_code != 302:
        await check_async_response(response)


class PublicClient:
    def __init__(
        self, *, base_url: str, timeout: float = 10.0, transport: httpx.BaseTransport | None = None
    ) -> None:
        validate_url(base_url)
        self._http = httpx.Client(
            base_url=base_url,
            timeout=timeout,
            transport=transport,
            trust_env=False,
            follow_redirects=False,
            event_hooks={"response": [public_response]},
        )
        self.marketplace = DiscoveryOperations(
            DiscoveryTransport(base_url=base_url).set_httpx_client(self._http)
        )
        self.network = NetworkOperations(NetworkTransport(base_url=base_url).set_httpx_client(self._http))
        self.files = PublicFiles(self._http)
        self.receipts = Receipts(AccessTransport(base_url=base_url).set_httpx_client(self._http))

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        self._http.close()


class AsyncPublicClient:
    def __init__(
        self,
        *,
        base_url: str,
        timeout: float = 10.0,
        transport: httpx.AsyncBaseTransport | None = None,
    ) -> None:
        validate_url(base_url)
        self._http = httpx.AsyncClient(
            base_url=base_url,
            timeout=timeout,
            transport=transport,
            trust_env=False,
            follow_redirects=False,
            event_hooks={"response": [async_public_response]},
        )
        self.marketplace = AsyncDiscoveryOperations(
            DiscoveryTransport(base_url=base_url).set_async_httpx_client(self._http)
        )
        self.network = AsyncNetworkOperations(
            NetworkTransport(base_url=base_url).set_async_httpx_client(self._http)
        )
        self.files = AsyncPublicFiles(self._http)
        self.receipts = AsyncReceipts(AccessTransport(base_url=base_url).set_async_httpx_client(self._http))

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        await self._http.aclose()
