from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.marketplace_market_map_page_response import MarketplaceMarketMapPageResponse
from ...models.supported_locale import SupportedLocale
from ...types import UNSET, Response, Unset


def _get_kwargs(
    market_map_slug: str,
    *,
    locale: SupportedLocale | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_locale: str | Unset = UNSET
    if not isinstance(locale, Unset):
        json_locale = locale.value

    params["locale"] = json_locale

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/marketplace/market-maps/{market_map_slug}".format(
            market_map_slug=quote(str(market_map_slug), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | MarketplaceMarketMapPageResponse | None:
    if response.status_code == 200:
        response_200 = MarketplaceMarketMapPageResponse.from_dict(response.json())

        return response_200

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | MarketplaceMarketMapPageResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    market_map_slug: str,
    *,
    client: AuthenticatedClient | Client,
    locale: SupportedLocale | Unset = UNSET,
) -> Response[Error | MarketplaceMarketMapPageResponse]:
    """Get a public market map

    Args:
        market_map_slug (str):
        locale (SupportedLocale | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MarketplaceMarketMapPageResponse]
    """

    kwargs = _get_kwargs(
        market_map_slug=market_map_slug,
        locale=locale,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    market_map_slug: str,
    *,
    client: AuthenticatedClient | Client,
    locale: SupportedLocale | Unset = UNSET,
) -> Error | MarketplaceMarketMapPageResponse | None:
    """Get a public market map

    Args:
        market_map_slug (str):
        locale (SupportedLocale | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MarketplaceMarketMapPageResponse
    """

    return sync_detailed(
        market_map_slug=market_map_slug,
        client=client,
        locale=locale,
    ).parsed


async def asyncio_detailed(
    market_map_slug: str,
    *,
    client: AuthenticatedClient | Client,
    locale: SupportedLocale | Unset = UNSET,
) -> Response[Error | MarketplaceMarketMapPageResponse]:
    """Get a public market map

    Args:
        market_map_slug (str):
        locale (SupportedLocale | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MarketplaceMarketMapPageResponse]
    """

    kwargs = _get_kwargs(
        market_map_slug=market_map_slug,
        locale=locale,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    market_map_slug: str,
    *,
    client: AuthenticatedClient | Client,
    locale: SupportedLocale | Unset = UNSET,
) -> Error | MarketplaceMarketMapPageResponse | None:
    """Get a public market map

    Args:
        market_map_slug (str):
        locale (SupportedLocale | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MarketplaceMarketMapPageResponse
    """

    return (
        await asyncio_detailed(
            market_map_slug=market_map_slug,
            client=client,
            locale=locale,
        )
    ).parsed
