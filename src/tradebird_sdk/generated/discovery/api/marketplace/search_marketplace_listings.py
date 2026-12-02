from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.marketplace_category_root_kind import MarketplaceCategoryRootKind
from ...models.marketplace_listing_search_response import MarketplaceListingSearchResponse
from ...models.supported_locale import SupportedLocale
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    locale: SupportedLocale | Unset = UNSET,
    q: str | Unset = UNSET,
    kind: MarketplaceCategoryRootKind | Unset = UNSET,
    country: str | Unset = UNSET,
    category_root: MarketplaceCategoryRootKind | Unset = UNSET,
    category: str | Unset = UNSET,
    facet: list[str] | Unset = UNSET,
    limit: int | Unset = 20,
    offset: int | Unset = 0,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_locale: str | Unset = UNSET
    if not isinstance(locale, Unset):
        json_locale = locale.value

    params["locale"] = json_locale

    params["q"] = q

    json_kind: str | Unset = UNSET
    if not isinstance(kind, Unset):
        json_kind = kind.value

    params["kind"] = json_kind

    params["country"] = country

    json_category_root: str | Unset = UNSET
    if not isinstance(category_root, Unset):
        json_category_root = category_root.value

    params["categoryRoot"] = json_category_root

    params["category"] = category

    json_facet: list[str] | Unset = UNSET
    if not isinstance(facet, Unset):
        json_facet = facet

    params["facet"] = json_facet

    params["limit"] = limit

    params["offset"] = offset

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/marketplace/listings/search",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | MarketplaceListingSearchResponse | None:
    if response.status_code == 200:
        response_200 = MarketplaceListingSearchResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | MarketplaceListingSearchResponse]:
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
    q: str | Unset = UNSET,
    kind: MarketplaceCategoryRootKind | Unset = UNSET,
    country: str | Unset = UNSET,
    category_root: MarketplaceCategoryRootKind | Unset = UNSET,
    category: str | Unset = UNSET,
    facet: list[str] | Unset = UNSET,
    limit: int | Unset = 20,
    offset: int | Unset = 0,
) -> Response[Error | MarketplaceListingSearchResponse]:
    """Search public product and service listings

     Returns one relevance-ranked Product/Service sequence. This typed
    catalogue endpoint is the public marketplace search contract.

    Args:
        locale (SupportedLocale | Unset):
        q (str | Unset):
        kind (MarketplaceCategoryRootKind | Unset):
        country (str | Unset):
        category_root (MarketplaceCategoryRootKind | Unset):
        category (str | Unset):
        facet (list[str] | Unset):
        limit (int | Unset):  Default: 20.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MarketplaceListingSearchResponse]
    """

    kwargs = _get_kwargs(
        locale=locale,
        q=q,
        kind=kind,
        country=country,
        category_root=category_root,
        category=category,
        facet=facet,
        limit=limit,
        offset=offset,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    locale: SupportedLocale | Unset = UNSET,
    q: str | Unset = UNSET,
    kind: MarketplaceCategoryRootKind | Unset = UNSET,
    country: str | Unset = UNSET,
    category_root: MarketplaceCategoryRootKind | Unset = UNSET,
    category: str | Unset = UNSET,
    facet: list[str] | Unset = UNSET,
    limit: int | Unset = 20,
    offset: int | Unset = 0,
) -> Error | MarketplaceListingSearchResponse | None:
    """Search public product and service listings

     Returns one relevance-ranked Product/Service sequence. This typed
    catalogue endpoint is the public marketplace search contract.

    Args:
        locale (SupportedLocale | Unset):
        q (str | Unset):
        kind (MarketplaceCategoryRootKind | Unset):
        country (str | Unset):
        category_root (MarketplaceCategoryRootKind | Unset):
        category (str | Unset):
        facet (list[str] | Unset):
        limit (int | Unset):  Default: 20.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MarketplaceListingSearchResponse
    """

    return sync_detailed(
        client=client,
        locale=locale,
        q=q,
        kind=kind,
        country=country,
        category_root=category_root,
        category=category,
        facet=facet,
        limit=limit,
        offset=offset,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    locale: SupportedLocale | Unset = UNSET,
    q: str | Unset = UNSET,
    kind: MarketplaceCategoryRootKind | Unset = UNSET,
    country: str | Unset = UNSET,
    category_root: MarketplaceCategoryRootKind | Unset = UNSET,
    category: str | Unset = UNSET,
    facet: list[str] | Unset = UNSET,
    limit: int | Unset = 20,
    offset: int | Unset = 0,
) -> Response[Error | MarketplaceListingSearchResponse]:
    """Search public product and service listings

     Returns one relevance-ranked Product/Service sequence. This typed
    catalogue endpoint is the public marketplace search contract.

    Args:
        locale (SupportedLocale | Unset):
        q (str | Unset):
        kind (MarketplaceCategoryRootKind | Unset):
        country (str | Unset):
        category_root (MarketplaceCategoryRootKind | Unset):
        category (str | Unset):
        facet (list[str] | Unset):
        limit (int | Unset):  Default: 20.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MarketplaceListingSearchResponse]
    """

    kwargs = _get_kwargs(
        locale=locale,
        q=q,
        kind=kind,
        country=country,
        category_root=category_root,
        category=category,
        facet=facet,
        limit=limit,
        offset=offset,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    locale: SupportedLocale | Unset = UNSET,
    q: str | Unset = UNSET,
    kind: MarketplaceCategoryRootKind | Unset = UNSET,
    country: str | Unset = UNSET,
    category_root: MarketplaceCategoryRootKind | Unset = UNSET,
    category: str | Unset = UNSET,
    facet: list[str] | Unset = UNSET,
    limit: int | Unset = 20,
    offset: int | Unset = 0,
) -> Error | MarketplaceListingSearchResponse | None:
    """Search public product and service listings

     Returns one relevance-ranked Product/Service sequence. This typed
    catalogue endpoint is the public marketplace search contract.

    Args:
        locale (SupportedLocale | Unset):
        q (str | Unset):
        kind (MarketplaceCategoryRootKind | Unset):
        country (str | Unset):
        category_root (MarketplaceCategoryRootKind | Unset):
        category (str | Unset):
        facet (list[str] | Unset):
        limit (int | Unset):  Default: 20.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MarketplaceListingSearchResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            locale=locale,
            q=q,
            kind=kind,
            country=country,
            category_root=category_root,
            category=category,
            facet=facet,
            limit=limit,
            offset=offset,
        )
    ).parsed
