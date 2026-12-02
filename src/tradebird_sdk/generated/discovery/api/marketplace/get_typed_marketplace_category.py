from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.marketplace_category_root_kind import MarketplaceCategoryRootKind
from ...models.marketplace_public_category_response import MarketplacePublicCategoryResponse
from ...models.supported_locale import SupportedLocale
from ...types import UNSET, Response, Unset


def _get_kwargs(
    root_kind: MarketplaceCategoryRootKind,
    category_slug: str,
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
        "url": "/api/v1/marketplace/categories/{root_kind}/{category_slug}".format(
            root_kind=quote(str(root_kind), safe=""),
            category_slug=quote(str(category_slug), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | MarketplacePublicCategoryResponse | None:
    if response.status_code == 200:
        response_200 = MarketplacePublicCategoryResponse.from_dict(response.json())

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
) -> Response[Error | MarketplacePublicCategoryResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    root_kind: MarketplaceCategoryRootKind,
    category_slug: str,
    *,
    client: AuthenticatedClient | Client,
    locale: SupportedLocale | Unset = UNSET,
) -> Response[Error | MarketplacePublicCategoryResponse]:
    """Get a public product or service category

    Args:
        root_kind (MarketplaceCategoryRootKind):
        category_slug (str):
        locale (SupportedLocale | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MarketplacePublicCategoryResponse]
    """

    kwargs = _get_kwargs(
        root_kind=root_kind,
        category_slug=category_slug,
        locale=locale,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    root_kind: MarketplaceCategoryRootKind,
    category_slug: str,
    *,
    client: AuthenticatedClient | Client,
    locale: SupportedLocale | Unset = UNSET,
) -> Error | MarketplacePublicCategoryResponse | None:
    """Get a public product or service category

    Args:
        root_kind (MarketplaceCategoryRootKind):
        category_slug (str):
        locale (SupportedLocale | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MarketplacePublicCategoryResponse
    """

    return sync_detailed(
        root_kind=root_kind,
        category_slug=category_slug,
        client=client,
        locale=locale,
    ).parsed


async def asyncio_detailed(
    root_kind: MarketplaceCategoryRootKind,
    category_slug: str,
    *,
    client: AuthenticatedClient | Client,
    locale: SupportedLocale | Unset = UNSET,
) -> Response[Error | MarketplacePublicCategoryResponse]:
    """Get a public product or service category

    Args:
        root_kind (MarketplaceCategoryRootKind):
        category_slug (str):
        locale (SupportedLocale | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MarketplacePublicCategoryResponse]
    """

    kwargs = _get_kwargs(
        root_kind=root_kind,
        category_slug=category_slug,
        locale=locale,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    root_kind: MarketplaceCategoryRootKind,
    category_slug: str,
    *,
    client: AuthenticatedClient | Client,
    locale: SupportedLocale | Unset = UNSET,
) -> Error | MarketplacePublicCategoryResponse | None:
    """Get a public product or service category

    Args:
        root_kind (MarketplaceCategoryRootKind):
        category_slug (str):
        locale (SupportedLocale | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MarketplacePublicCategoryResponse
    """

    return (
        await asyncio_detailed(
            root_kind=root_kind,
            category_slug=category_slug,
            client=client,
            locale=locale,
        )
    ).parsed
