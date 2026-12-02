from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.marketplace_category_root_kind import MarketplaceCategoryRootKind
from ...models.marketplace_company_directory_response import MarketplaceCompanyDirectoryResponse
from ...models.supported_locale import SupportedLocale
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    locale: SupportedLocale | Unset = UNSET,
    q: str | Unset = UNSET,
    category_root: MarketplaceCategoryRootKind | Unset = UNSET,
    category: str | Unset = UNSET,
    country: str | Unset = UNSET,
    limit: int | Unset = 24,
    offset: int | Unset = 0,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_locale: str | Unset = UNSET
    if not isinstance(locale, Unset):
        json_locale = locale.value

    params["locale"] = json_locale

    params["q"] = q

    json_category_root: str | Unset = UNSET
    if not isinstance(category_root, Unset):
        json_category_root = category_root.value

    params["categoryRoot"] = json_category_root

    params["category"] = category

    params["country"] = country

    params["limit"] = limit

    params["offset"] = offset

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/marketplace/companies",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | MarketplaceCompanyDirectoryResponse | None:
    if response.status_code == 200:
        response_200 = MarketplaceCompanyDirectoryResponse.from_dict(response.json())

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
) -> Response[Error | MarketplaceCompanyDirectoryResponse]:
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
    category_root: MarketplaceCategoryRootKind | Unset = UNSET,
    category: str | Unset = UNSET,
    country: str | Unset = UNSET,
    limit: int | Unset = 24,
    offset: int | Unset = 0,
) -> Response[Error | MarketplaceCompanyDirectoryResponse]:
    """Search public company profiles

     Returns current public Supplier Profiles with deterministic search,
    typed Product or Service Category narrowing, country narrowing,
    filter counts, and pagination.

    Args:
        locale (SupportedLocale | Unset):
        q (str | Unset):
        category_root (MarketplaceCategoryRootKind | Unset):
        category (str | Unset):
        country (str | Unset):
        limit (int | Unset):  Default: 24.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MarketplaceCompanyDirectoryResponse]
    """

    kwargs = _get_kwargs(
        locale=locale,
        q=q,
        category_root=category_root,
        category=category,
        country=country,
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
    category_root: MarketplaceCategoryRootKind | Unset = UNSET,
    category: str | Unset = UNSET,
    country: str | Unset = UNSET,
    limit: int | Unset = 24,
    offset: int | Unset = 0,
) -> Error | MarketplaceCompanyDirectoryResponse | None:
    """Search public company profiles

     Returns current public Supplier Profiles with deterministic search,
    typed Product or Service Category narrowing, country narrowing,
    filter counts, and pagination.

    Args:
        locale (SupportedLocale | Unset):
        q (str | Unset):
        category_root (MarketplaceCategoryRootKind | Unset):
        category (str | Unset):
        country (str | Unset):
        limit (int | Unset):  Default: 24.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MarketplaceCompanyDirectoryResponse
    """

    return sync_detailed(
        client=client,
        locale=locale,
        q=q,
        category_root=category_root,
        category=category,
        country=country,
        limit=limit,
        offset=offset,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    locale: SupportedLocale | Unset = UNSET,
    q: str | Unset = UNSET,
    category_root: MarketplaceCategoryRootKind | Unset = UNSET,
    category: str | Unset = UNSET,
    country: str | Unset = UNSET,
    limit: int | Unset = 24,
    offset: int | Unset = 0,
) -> Response[Error | MarketplaceCompanyDirectoryResponse]:
    """Search public company profiles

     Returns current public Supplier Profiles with deterministic search,
    typed Product or Service Category narrowing, country narrowing,
    filter counts, and pagination.

    Args:
        locale (SupportedLocale | Unset):
        q (str | Unset):
        category_root (MarketplaceCategoryRootKind | Unset):
        category (str | Unset):
        country (str | Unset):
        limit (int | Unset):  Default: 24.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MarketplaceCompanyDirectoryResponse]
    """

    kwargs = _get_kwargs(
        locale=locale,
        q=q,
        category_root=category_root,
        category=category,
        country=country,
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
    category_root: MarketplaceCategoryRootKind | Unset = UNSET,
    category: str | Unset = UNSET,
    country: str | Unset = UNSET,
    limit: int | Unset = 24,
    offset: int | Unset = 0,
) -> Error | MarketplaceCompanyDirectoryResponse | None:
    """Search public company profiles

     Returns current public Supplier Profiles with deterministic search,
    typed Product or Service Category narrowing, country narrowing,
    filter counts, and pagination.

    Args:
        locale (SupportedLocale | Unset):
        q (str | Unset):
        category_root (MarketplaceCategoryRootKind | Unset):
        category (str | Unset):
        country (str | Unset):
        limit (int | Unset):  Default: 24.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MarketplaceCompanyDirectoryResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            locale=locale,
            q=q,
            category_root=category_root,
            category=category,
            country=country,
            limit=limit,
            offset=offset,
        )
    ).parsed
