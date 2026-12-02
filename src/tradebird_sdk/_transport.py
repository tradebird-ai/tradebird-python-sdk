"""Explicit credentials and bounded HTTP behavior shared by generated transports."""

from __future__ import annotations

import asyncio
import time
from collections.abc import Awaitable, Callable, Generator
from typing import Any, Protocol, TypeVar, cast
from uuid import UUID

import httpx

T_co = TypeVar("T_co", covariant=True)


class APIError(Exception):
    def __init__(
        self, status: int, code: str, request_id: str | None, current_version_id: UUID | None = None
    ) -> None:
        self.current_version_id = current_version_id
        self.status = status
        self.code = code
        self.request_id = request_id
        super().__init__(
            f"Tradebird HTTP {status}: {code}" + (f" ({request_id})" if request_id else "")
        )


class TransportError(Exception):
    """No definite service response. A mutation may already have been accepted."""


class ProtocolError(Exception):
    pass


class ParsedResponse(Protocol[T_co]):
    @property
    def parsed(self) -> T_co | None: ...


class Bearer(httpx.Auth):
    def __init__(self, provider: Callable[[], str]) -> None:
        self._provider = provider

    def token(self) -> str:
        token = self._provider()
        if not token or token.strip() != token or "\n" in token or "\r" in token:
            raise ValueError("A nonempty bearer credential is required")
        return token

    def auth_flow(self, request: httpx.Request) -> Generator[httpx.Request, httpx.Response, None]:
        request.headers["Authorization"] = "Bearer " + self.token()
        # The server resolves the tenant from this credential.
        request.headers.pop("X-Tenant-Id", None)
        request.headers.pop("Cookie", None)
        yield request


def check_response(response: httpx.Response) -> None:
    if response.is_success:
        return
    response.read()
    code, request_id = "unexpected_response", response.headers.get("X-Request-Id")
    current_version_id: UUID | None = None
    try:
        body = response.json()
        if isinstance(body, dict):
            body = cast(dict[str, Any], body)
            if isinstance(body.get("error"), dict):
                body = cast(dict[str, Any], body["error"])
            if isinstance(body.get("code"), str):
                code = body["code"]
            if isinstance(body.get("current_version_id"), str):
                current_version_id = UUID(body["current_version_id"])
            if isinstance(body.get("request_id"), str):
                request_id = body["request_id"]
    except ValueError:
        pass
    raise APIError(response.status_code, code, request_id, current_version_id)


async def check_async_response(response: httpx.Response) -> None:
    if not response.is_success:
        await response.aread()
        check_response(response)


def credential(api_key: str | None, token_provider: Callable[[], str] | None) -> Bearer:
    if (api_key is None) == (token_provider is None):
        raise ValueError("Supply exactly one of api_key or token_provider")
    if token_provider is not None:
        return Bearer(token_provider)
    assert api_key is not None
    return Bearer(lambda: api_key)


def call[T](fn: Callable[[], ParsedResponse[object]], model: type[T], *, retry: bool) -> T:
    for attempt in range(3):
        try:
            value = fn().parsed
            if not isinstance(value, model):
                raise ProtocolError("Unexpected response shape")
            return value
        except (httpx.TransportError, APIError) as exc:
            transient = isinstance(exc, httpx.TransportError) or exc.status in (429, 502, 503, 504)
            if not retry or not transient or attempt == 2:
                if isinstance(exc, httpx.TransportError):
                    raise TransportError("No definite Tradebird response") from exc
                raise
            time.sleep(0.1 * 2**attempt)
    raise AssertionError("unreachable")


async def acall[T](
    fn: Callable[[], Awaitable[ParsedResponse[object]]], model: type[T], *, retry: bool
) -> T:
    for attempt in range(3):
        try:
            value = (await fn()).parsed
            if not isinstance(value, model):
                raise ProtocolError("Unexpected response shape")
            return value
        except (httpx.TransportError, APIError) as exc:
            transient = isinstance(exc, httpx.TransportError) or exc.status in (429, 502, 503, 504)
            if not retry or not transient or attempt == 2:
                if isinstance(exc, httpx.TransportError):
                    raise TransportError("No definite Tradebird response") from exc
                raise
            await asyncio.sleep(0.1 * 2**attempt)
    raise AssertionError("unreachable")


def validate_url(base_url: str) -> None:
    url = httpx.URL(base_url)
    if url.scheme != "https" and not (
        url.scheme == "http" and url.host in ("localhost", "127.0.0.1", "::1")
    ):
        raise ValueError("Use HTTPS or an explicit loopback development URL")
    if url.username or url.password or url.query or url.fragment:
        raise ValueError("The API URL must not contain credentials, a query or a fragment")
