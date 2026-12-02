from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.approve_buying_space_seller_agent_outreach_request import (
    ApproveBuyingSpaceSellerAgentOutreachRequest,
)
from ...models.buying_space_outreach_batch import BuyingSpaceOutreachBatch
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    id: UUID,
    *,
    body: ApproveBuyingSpaceSellerAgentOutreachRequest,
    x_tenant_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Tenant-Id"] = x_tenant_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/buying-spaces/{id}/outreach/approve".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> BuyingSpaceOutreachBatch | Error:
    if response.status_code == 200:
        response_200 = BuyingSpaceOutreachBatch.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[BuyingSpaceOutreachBatch | Error]:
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
    body: ApproveBuyingSpaceSellerAgentOutreachRequest,
    x_tenant_id: str,
) -> Response[BuyingSpaceOutreachBatch | Error]:
    """Approve a supplier outreach batch

     Approve the exact reviewed batch. Use [Get a supplier outreach
    batch](#tag/buying/GET/workspace/buying-spaces/{id}/outreach/{batch_id}) to check its progress and
    each available outcome.

    Args:
        id (UUID):
        x_tenant_id (str):
        body (ApproveBuyingSpaceSellerAgentOutreachRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BuyingSpaceOutreachBatch | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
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
    body: ApproveBuyingSpaceSellerAgentOutreachRequest,
    x_tenant_id: str,
) -> BuyingSpaceOutreachBatch | Error | None:
    """Approve a supplier outreach batch

     Approve the exact reviewed batch. Use [Get a supplier outreach
    batch](#tag/buying/GET/workspace/buying-spaces/{id}/outreach/{batch_id}) to check its progress and
    each available outcome.

    Args:
        id (UUID):
        x_tenant_id (str):
        body (ApproveBuyingSpaceSellerAgentOutreachRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BuyingSpaceOutreachBatch | Error
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
        x_tenant_id=x_tenant_id,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ApproveBuyingSpaceSellerAgentOutreachRequest,
    x_tenant_id: str,
) -> Response[BuyingSpaceOutreachBatch | Error]:
    """Approve a supplier outreach batch

     Approve the exact reviewed batch. Use [Get a supplier outreach
    batch](#tag/buying/GET/workspace/buying-spaces/{id}/outreach/{batch_id}) to check its progress and
    each available outcome.

    Args:
        id (UUID):
        x_tenant_id (str):
        body (ApproveBuyingSpaceSellerAgentOutreachRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BuyingSpaceOutreachBatch | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        x_tenant_id=x_tenant_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ApproveBuyingSpaceSellerAgentOutreachRequest,
    x_tenant_id: str,
) -> BuyingSpaceOutreachBatch | Error | None:
    """Approve a supplier outreach batch

     Approve the exact reviewed batch. Use [Get a supplier outreach
    batch](#tag/buying/GET/workspace/buying-spaces/{id}/outreach/{batch_id}) to check its progress and
    each available outcome.

    Args:
        id (UUID):
        x_tenant_id (str):
        body (ApproveBuyingSpaceSellerAgentOutreachRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BuyingSpaceOutreachBatch | Error
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
            x_tenant_id=x_tenant_id,
        )
    ).parsed
