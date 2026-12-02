from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.selling_product_variant import SellingProductVariant
from ...types import Response


def _get_kwargs(
    variant_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspace/supplier/product-variants/{variant_id}".format(
            variant_id=quote(str(variant_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | SellingProductVariant:
    if response.status_code == 200:
        response_200 = SellingProductVariant.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | SellingProductVariant]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    variant_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | SellingProductVariant]:
    """Get a supplier product variant

     Read one private supplier catalogue resource. Requires supplier:read.

    Args:
        variant_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SellingProductVariant]
    """

    kwargs = _get_kwargs(
        variant_id=variant_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    variant_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Error | SellingProductVariant | None:
    """Get a supplier product variant

     Read one private supplier catalogue resource. Requires supplier:read.

    Args:
        variant_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SellingProductVariant
    """

    return sync_detailed(
        variant_id=variant_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    variant_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | SellingProductVariant]:
    """Get a supplier product variant

     Read one private supplier catalogue resource. Requires supplier:read.

    Args:
        variant_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SellingProductVariant]
    """

    kwargs = _get_kwargs(
        variant_id=variant_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    variant_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Error | SellingProductVariant | None:
    """Get a supplier product variant

     Read one private supplier catalogue resource. Requires supplier:read.

    Args:
        variant_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SellingProductVariant
    """

    return (
        await asyncio_detailed(
            variant_id=variant_id,
            client=client,
        )
    ).parsed
