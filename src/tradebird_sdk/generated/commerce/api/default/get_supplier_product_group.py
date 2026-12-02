from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.seller_product_group import SellerProductGroup
from ...types import Response


def _get_kwargs(
    product_group_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspace/supplier/product-groups/{product_group_id}".format(
            product_group_id=quote(str(product_group_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | SellerProductGroup:
    if response.status_code == 200:
        response_200 = SellerProductGroup.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | SellerProductGroup]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    product_group_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | SellerProductGroup]:
    """Get a supplier product group

     Read one private supplier catalogue resource. Requires supplier:read.

    Args:
        product_group_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SellerProductGroup]
    """

    kwargs = _get_kwargs(
        product_group_id=product_group_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    product_group_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Error | SellerProductGroup | None:
    """Get a supplier product group

     Read one private supplier catalogue resource. Requires supplier:read.

    Args:
        product_group_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SellerProductGroup
    """

    return sync_detailed(
        product_group_id=product_group_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    product_group_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | SellerProductGroup]:
    """Get a supplier product group

     Read one private supplier catalogue resource. Requires supplier:read.

    Args:
        product_group_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SellerProductGroup]
    """

    kwargs = _get_kwargs(
        product_group_id=product_group_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    product_group_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Error | SellerProductGroup | None:
    """Get a supplier product group

     Read one private supplier catalogue resource. Requires supplier:read.

    Args:
        product_group_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SellerProductGroup
    """

    return (
        await asyncio_detailed(
            product_group_id=product_group_id,
            client=client,
        )
    ).parsed
