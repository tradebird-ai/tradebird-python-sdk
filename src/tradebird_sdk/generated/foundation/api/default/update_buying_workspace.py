from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.buying_space_with_sessions import BuyingSpaceWithSessions
from ...models.error import Error
from ...models.update_buying_space_request import UpdateBuyingSpaceRequest
from ...types import Response


def _get_kwargs(
    id: UUID,
    *,
    body: UpdateBuyingSpaceRequest,
    idempotency_key: str,
    x_tenant_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    headers["X-Tenant-Id"] = x_tenant_id

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v1/workspace/buying-spaces/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> BuyingSpaceWithSessions | Error:
    if response.status_code == 200:
        response_200 = BuyingSpaceWithSessions.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[BuyingSpaceWithSessions | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateBuyingSpaceRequest,
    idempotency_key: str,
    x_tenant_id: str,
) -> Response[BuyingSpaceWithSessions | Error]:
    """Update a buying space

     Rename an accessible buying workspace. A company key requires an explicit write or manage grant for
    this workspace.

    Args:
        id (UUID):
        idempotency_key (str):
        x_tenant_id (str):
        body (UpdateBuyingSpaceRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BuyingSpaceWithSessions | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        idempotency_key=idempotency_key,
        x_tenant_id=x_tenant_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateBuyingSpaceRequest,
    idempotency_key: str,
    x_tenant_id: str,
) -> BuyingSpaceWithSessions | Error | None:
    """Update a buying space

     Rename an accessible buying workspace. A company key requires an explicit write or manage grant for
    this workspace.

    Args:
        id (UUID):
        idempotency_key (str):
        x_tenant_id (str):
        body (UpdateBuyingSpaceRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BuyingSpaceWithSessions | Error
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
        x_tenant_id=x_tenant_id,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateBuyingSpaceRequest,
    idempotency_key: str,
    x_tenant_id: str,
) -> Response[BuyingSpaceWithSessions | Error]:
    """Update a buying space

     Rename an accessible buying workspace. A company key requires an explicit write or manage grant for
    this workspace.

    Args:
        id (UUID):
        idempotency_key (str):
        x_tenant_id (str):
        body (UpdateBuyingSpaceRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BuyingSpaceWithSessions | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        idempotency_key=idempotency_key,
        x_tenant_id=x_tenant_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateBuyingSpaceRequest,
    idempotency_key: str,
    x_tenant_id: str,
) -> BuyingSpaceWithSessions | Error | None:
    """Update a buying space

     Rename an accessible buying workspace. A company key requires an explicit write or manage grant for
    this workspace.

    Args:
        id (UUID):
        idempotency_key (str):
        x_tenant_id (str):
        body (UpdateBuyingSpaceRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BuyingSpaceWithSessions | Error
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            x_tenant_id=x_tenant_id,
        )
    ).parsed
