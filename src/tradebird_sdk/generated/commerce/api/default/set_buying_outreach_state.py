from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.buying_space_outreach_batch import BuyingSpaceOutreachBatch
from ...models.error import Error
from ...models.outreach_state import OutreachState
from ...types import Response


def _get_kwargs(
    id: UUID,
    batch_id: UUID,
    *,
    body: OutreachState,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/workspace/buying/{id}/outreach/{batch_id}/state".format(
            id=quote(str(id), safe=""),
            batch_id=quote(str(batch_id), safe=""),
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
    batch_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: OutreachState,
) -> Response[BuyingSpaceOutreachBatch | Error]:
    """Pause or resume an outreach batch

    Args:
        id (UUID):
        batch_id (UUID):
        body (OutreachState):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BuyingSpaceOutreachBatch | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        batch_id=batch_id,
        body=body,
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
    body: OutreachState,
) -> BuyingSpaceOutreachBatch | Error | None:
    """Pause or resume an outreach batch

    Args:
        id (UUID):
        batch_id (UUID):
        body (OutreachState):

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
        body=body,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    batch_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: OutreachState,
) -> Response[BuyingSpaceOutreachBatch | Error]:
    """Pause or resume an outreach batch

    Args:
        id (UUID):
        batch_id (UUID):
        body (OutreachState):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BuyingSpaceOutreachBatch | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        batch_id=batch_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    batch_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: OutreachState,
) -> BuyingSpaceOutreachBatch | Error | None:
    """Pause or resume an outreach batch

    Args:
        id (UUID):
        batch_id (UUID):
        body (OutreachState):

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
            body=body,
        )
    ).parsed
