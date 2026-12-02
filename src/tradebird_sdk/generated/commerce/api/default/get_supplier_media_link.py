from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.seller_media_link import SellerMediaLink
from ...types import Response


def _get_kwargs(
    media_link_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspace/supplier/media/links/{media_link_id}".format(
            media_link_id=quote(str(media_link_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | SellerMediaLink:
    if response.status_code == 200:
        response_200 = SellerMediaLink.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | SellerMediaLink]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    media_link_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | SellerMediaLink]:
    """Get a supplier media placement

     Read one private supplier catalogue resource. Requires supplier:read.

    Args:
        media_link_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SellerMediaLink]
    """

    kwargs = _get_kwargs(
        media_link_id=media_link_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    media_link_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Error | SellerMediaLink | None:
    """Get a supplier media placement

     Read one private supplier catalogue resource. Requires supplier:read.

    Args:
        media_link_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SellerMediaLink
    """

    return sync_detailed(
        media_link_id=media_link_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    media_link_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | SellerMediaLink]:
    """Get a supplier media placement

     Read one private supplier catalogue resource. Requires supplier:read.

    Args:
        media_link_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SellerMediaLink]
    """

    kwargs = _get_kwargs(
        media_link_id=media_link_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    media_link_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Error | SellerMediaLink | None:
    """Get a supplier media placement

     Read one private supplier catalogue resource. Requires supplier:read.

    Args:
        media_link_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SellerMediaLink
    """

    return (
        await asyncio_detailed(
            media_link_id=media_link_id,
            client=client,
        )
    ).parsed
