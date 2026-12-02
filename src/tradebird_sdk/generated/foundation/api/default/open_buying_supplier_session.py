from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.buying_space_seller import BuyingSpaceSeller
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    id: UUID,
    seller_id: UUID,
    *,
    idempotency_key: str,
    x_tenant_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    headers["X-Tenant-Id"] = x_tenant_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/buying-spaces/{id}/suppliers/{seller_id}/session".format(
            id=quote(str(id), safe=""),
            seller_id=quote(str(seller_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> BuyingSpaceSeller | Error:
    if response.status_code == 200:
        response_200 = BuyingSpaceSeller.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[BuyingSpaceSeller | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    seller_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    idempotency_key: str,
    x_tenant_id: str,
) -> Response[BuyingSpaceSeller | Error]:
    """Open a buying space's supplier conversation

    Args:
        id (UUID):
        seller_id (UUID):
        idempotency_key (str):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BuyingSpaceSeller | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        seller_id=seller_id,
        idempotency_key=idempotency_key,
        x_tenant_id=x_tenant_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    seller_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    idempotency_key: str,
    x_tenant_id: str,
) -> BuyingSpaceSeller | Error | None:
    """Open a buying space's supplier conversation

    Args:
        id (UUID):
        seller_id (UUID):
        idempotency_key (str):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BuyingSpaceSeller | Error
    """

    return sync_detailed(
        id=id,
        seller_id=seller_id,
        client=client,
        idempotency_key=idempotency_key,
        x_tenant_id=x_tenant_id,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    seller_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    idempotency_key: str,
    x_tenant_id: str,
) -> Response[BuyingSpaceSeller | Error]:
    """Open a buying space's supplier conversation

    Args:
        id (UUID):
        seller_id (UUID):
        idempotency_key (str):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BuyingSpaceSeller | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        seller_id=seller_id,
        idempotency_key=idempotency_key,
        x_tenant_id=x_tenant_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    seller_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    idempotency_key: str,
    x_tenant_id: str,
) -> BuyingSpaceSeller | Error | None:
    """Open a buying space's supplier conversation

    Args:
        id (UUID):
        seller_id (UUID):
        idempotency_key (str):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BuyingSpaceSeller | Error
    """

    return (
        await asyncio_detailed(
            id=id,
            seller_id=seller_id,
            client=client,
            idempotency_key=idempotency_key,
            x_tenant_id=x_tenant_id,
        )
    ).parsed
