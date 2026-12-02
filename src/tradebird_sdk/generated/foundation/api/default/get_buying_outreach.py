from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.buying_space_outreach_batch import BuyingSpaceOutreachBatch
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    id: UUID,
    batch_id: UUID,
    *,
    x_tenant_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Tenant-Id"] = x_tenant_id

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspace/buying-spaces/{id}/outreach/{batch_id}".format(
            id=quote(str(id), safe=""),
            batch_id=quote(str(batch_id), safe=""),
        ),
    }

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
    batch_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_tenant_id: str,
) -> Response[BuyingSpaceOutreachBatch | Error]:
    """Get a supplier outreach batch

     Use the batch ID from [Draft supplier outreach](#tag/buying/POST/workspace/buying-
    spaces/{id}/outreach) or [List outreach batches](#tag/buying/GET/workspace/buying-
    spaces/{id}/outreach) to inspect the draft, progress, and available outcomes.

    Args:
        id (UUID):
        batch_id (UUID):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BuyingSpaceOutreachBatch | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        batch_id=batch_id,
        x_tenant_id=x_tenant_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    batch_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_tenant_id: str,
) -> BuyingSpaceOutreachBatch | Error | None:
    """Get a supplier outreach batch

     Use the batch ID from [Draft supplier outreach](#tag/buying/POST/workspace/buying-
    spaces/{id}/outreach) or [List outreach batches](#tag/buying/GET/workspace/buying-
    spaces/{id}/outreach) to inspect the draft, progress, and available outcomes.

    Args:
        id (UUID):
        batch_id (UUID):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BuyingSpaceOutreachBatch | Error
    """

    return sync_detailed(
        id=id,
        batch_id=batch_id,
        client=client,
        x_tenant_id=x_tenant_id,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    batch_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_tenant_id: str,
) -> Response[BuyingSpaceOutreachBatch | Error]:
    """Get a supplier outreach batch

     Use the batch ID from [Draft supplier outreach](#tag/buying/POST/workspace/buying-
    spaces/{id}/outreach) or [List outreach batches](#tag/buying/GET/workspace/buying-
    spaces/{id}/outreach) to inspect the draft, progress, and available outcomes.

    Args:
        id (UUID):
        batch_id (UUID):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BuyingSpaceOutreachBatch | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        batch_id=batch_id,
        x_tenant_id=x_tenant_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    batch_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_tenant_id: str,
) -> BuyingSpaceOutreachBatch | Error | None:
    """Get a supplier outreach batch

     Use the batch ID from [Draft supplier outreach](#tag/buying/POST/workspace/buying-
    spaces/{id}/outreach) or [List outreach batches](#tag/buying/GET/workspace/buying-
    spaces/{id}/outreach) to inspect the draft, progress, and available outcomes.

    Args:
        id (UUID):
        batch_id (UUID):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BuyingSpaceOutreachBatch | Error
    """

    return (
        await asyncio_detailed(
            id=id,
            batch_id=batch_id,
            client=client,
            x_tenant_id=x_tenant_id,
        )
    ).parsed
