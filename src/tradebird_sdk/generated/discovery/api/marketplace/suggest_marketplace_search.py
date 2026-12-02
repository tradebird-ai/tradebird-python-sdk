from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.marketplace_search_suggestions_response import MarketplaceSearchSuggestionsResponse
from ...models.supported_locale import SupportedLocale
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    locale: SupportedLocale | Unset = UNSET,
    q: str,
    country: str | Unset = UNSET,
    limit: int | Unset = 8,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_locale: str | Unset = UNSET
    if not isinstance(locale, Unset):
        json_locale = locale.value

    params["locale"] = json_locale

    params["q"] = q

    params["country"] = country

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/marketplace/search/suggestions",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | MarketplaceSearchSuggestionsResponse | None:
    if response.status_code == 200:
        response_200 = MarketplaceSearchSuggestionsResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | MarketplaceSearchSuggestionsResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    locale: SupportedLocale | Unset = UNSET,
    q: str,
    country: str | Unset = UNSET,
    limit: int | Unset = 8,
) -> Response[Error | MarketplaceSearchSuggestionsResponse]:
    """Suggest marketplace search destinations

     Use a search phrase to get matching company, category, product, or service destinations. Follow the
    returned canonical URLs.

    Args:
        locale (SupportedLocale | Unset):
        q (str):
        country (str | Unset):
        limit (int | Unset):  Default: 8.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MarketplaceSearchSuggestionsResponse]
    """

    kwargs = _get_kwargs(
        locale=locale,
        q=q,
        country=country,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    locale: SupportedLocale | Unset = UNSET,
    q: str,
    country: str | Unset = UNSET,
    limit: int | Unset = 8,
) -> Error | MarketplaceSearchSuggestionsResponse | None:
    """Suggest marketplace search destinations

     Use a search phrase to get matching company, category, product, or service destinations. Follow the
    returned canonical URLs.

    Args:
        locale (SupportedLocale | Unset):
        q (str):
        country (str | Unset):
        limit (int | Unset):  Default: 8.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MarketplaceSearchSuggestionsResponse
    """

    return sync_detailed(
        client=client,
        locale=locale,
        q=q,
        country=country,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    locale: SupportedLocale | Unset = UNSET,
    q: str,
    country: str | Unset = UNSET,
    limit: int | Unset = 8,
) -> Response[Error | MarketplaceSearchSuggestionsResponse]:
    """Suggest marketplace search destinations

     Use a search phrase to get matching company, category, product, or service destinations. Follow the
    returned canonical URLs.

    Args:
        locale (SupportedLocale | Unset):
        q (str):
        country (str | Unset):
        limit (int | Unset):  Default: 8.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MarketplaceSearchSuggestionsResponse]
    """

    kwargs = _get_kwargs(
        locale=locale,
        q=q,
        country=country,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    locale: SupportedLocale | Unset = UNSET,
    q: str,
    country: str | Unset = UNSET,
    limit: int | Unset = 8,
) -> Error | MarketplaceSearchSuggestionsResponse | None:
    """Suggest marketplace search destinations

     Use a search phrase to get matching company, category, product, or service destinations. Follow the
    returned canonical URLs.

    Args:
        locale (SupportedLocale | Unset):
        q (str):
        country (str | Unset):
        limit (int | Unset):  Default: 8.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MarketplaceSearchSuggestionsResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            locale=locale,
            q=q,
            country=country,
            limit=limit,
        )
    ).parsed
