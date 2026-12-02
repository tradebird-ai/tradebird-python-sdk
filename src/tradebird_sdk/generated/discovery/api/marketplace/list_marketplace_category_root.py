from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.marketplace_category_root_kind import MarketplaceCategoryRootKind
from ...models.marketplace_category_root_response import MarketplaceCategoryRootResponse
from ...models.supported_locale import SupportedLocale
from ...types import UNSET, Response, Unset


def _get_kwargs(
    root_kind: MarketplaceCategoryRootKind,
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
        "url": "/api/v1/marketplace/category-roots/{root_kind}".format(
            root_kind=quote(str(root_kind), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | MarketplaceCategoryRootResponse | None:
    if response.status_code == 200:
        response_200 = MarketplaceCategoryRootResponse.from_dict(response.json())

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
) -> Response[Error | MarketplaceCategoryRootResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    root_kind: MarketplaceCategoryRootKind,
    *,
    client: AuthenticatedClient | Client,
    locale: SupportedLocale | Unset = UNSET,
) -> Response[Error | MarketplaceCategoryRootResponse]:
    """List public product or service categories

    Args:
        root_kind (MarketplaceCategoryRootKind):
        locale (SupportedLocale | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MarketplaceCategoryRootResponse]
    """

    kwargs = _get_kwargs(
        root_kind=root_kind,
        locale=locale,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    root_kind: MarketplaceCategoryRootKind,
    *,
    client: AuthenticatedClient | Client,
    locale: SupportedLocale | Unset = UNSET,
) -> Error | MarketplaceCategoryRootResponse | None:
    """List public product or service categories

    Args:
        root_kind (MarketplaceCategoryRootKind):
        locale (SupportedLocale | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MarketplaceCategoryRootResponse
    """

    return sync_detailed(
        root_kind=root_kind,
        client=client,
        locale=locale,
    ).parsed


async def asyncio_detailed(
    root_kind: MarketplaceCategoryRootKind,
    *,
    client: AuthenticatedClient | Client,
    locale: SupportedLocale | Unset = UNSET,
) -> Response[Error | MarketplaceCategoryRootResponse]:
    """List public product or service categories

    Args:
        root_kind (MarketplaceCategoryRootKind):
        locale (SupportedLocale | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MarketplaceCategoryRootResponse]
    """

    kwargs = _get_kwargs(
        root_kind=root_kind,
        locale=locale,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    root_kind: MarketplaceCategoryRootKind,
    *,
    client: AuthenticatedClient | Client,
    locale: SupportedLocale | Unset = UNSET,
) -> Error | MarketplaceCategoryRootResponse | None:
    """List public product or service categories

    Args:
        root_kind (MarketplaceCategoryRootKind):
        locale (SupportedLocale | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MarketplaceCategoryRootResponse
    """

    return (
        await asyncio_detailed(
            root_kind=root_kind,
            client=client,
            locale=locale,
        )
    ).parsed
