"""Bounded public downloads. Redirects are returned for the caller to inspect."""

from __future__ import annotations

from dataclasses import dataclass
from urllib.parse import quote
from uuid import UUID

import httpx

from .._transport import ProtocolError, TransportError, check_async_response, check_response

MAX_PUBLIC_BYTES = 32 << 20


@dataclass(frozen=True)
class PublicRedirect:
    location: str


def redirect(response: httpx.Response) -> PublicRedirect:
    location = response.headers.get("location")
    if not location:
        raise ProtocolError("Public media redirect has no Location header")
    return PublicRedirect(location)


def xml_body(value: bytes | PublicRedirect) -> bytes:
    if isinstance(value, PublicRedirect):
        raise ProtocolError("Unexpected sitemap redirect; no destination was followed")
    return value


class PublicFiles:
    def __init__(self, client: httpx.Client) -> None:
        self._client = client

    def _download(self, method: str, path: str) -> bytes | PublicRedirect:
        try:
            with self._client.stream(method, path) as response:
                if response.status_code == 302:
                    return redirect(response)
                check_response(response)
                content = bytearray()
                for chunk in response.iter_bytes():
                    if len(content) + len(chunk) > MAX_PUBLIC_BYTES:
                        raise ProtocolError("Public download exceeds the 32 MiB limit")
                    content.extend(chunk)
                return bytes(content)
        except httpx.TransportError as exc:
            raise TransportError("Public download was interrupted") from exc

    def media(self, id: UUID) -> bytes | PublicRedirect:
        """Read public media bytes or its explicit redirect; never follow it automatically."""
        return self._download("GET", f"/api/v1/marketplace/media/{id}")

    def sitemap_index(self) -> bytes:
        return xml_body(self._download("GET", "/api/v1/marketplace/sitemap.xml"))

    def sitemap_file(self, name: str) -> bytes:
        return xml_body(
            self._download("GET", f"/api/v1/marketplace/sitemaps/{quote(name, safe='')}")
        )


class AsyncPublicFiles:
    def __init__(self, client: httpx.AsyncClient) -> None:
        self._client = client

    async def _download(self, method: str, path: str) -> bytes | PublicRedirect:
        try:
            async with self._client.stream(method, path) as response:
                if response.status_code == 302:
                    return redirect(response)
                await check_async_response(response)
                content = bytearray()
                async for chunk in response.aiter_bytes():
                    if len(content) + len(chunk) > MAX_PUBLIC_BYTES:
                        raise ProtocolError("Public download exceeds the 32 MiB limit")
                    content.extend(chunk)
                return bytes(content)
        except httpx.TransportError as exc:
            raise TransportError("Public download was interrupted") from exc

    async def media(self, id: UUID) -> bytes | PublicRedirect:
        return await self._download("GET", f"/api/v1/marketplace/media/{id}")

    async def sitemap_index(self) -> bytes:
        return xml_body(await self._download("GET", "/api/v1/marketplace/sitemap.xml"))

    async def sitemap_file(self, name: str) -> bytes:
        return xml_body(
            await self._download("GET", f"/api/v1/marketplace/sitemaps/{quote(name, safe='')}")
        )
