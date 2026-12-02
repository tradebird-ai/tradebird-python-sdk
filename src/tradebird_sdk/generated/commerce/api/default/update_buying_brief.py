from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.buying_space_brief import BuyingSpaceBrief
from ...models.buying_space_with_sessions import BuyingSpaceWithSessions
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    id: UUID,
    *,
    body: BuyingSpaceBrief,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/workspace/buying/{id}/brief".format(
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
    body: BuyingSpaceBrief,
) -> Response[BuyingSpaceWithSessions | Error]:
    """Update a buying space brief

     Replaces the brief of a currently accessible buying space. Company keys require an explicit space
    write grant. Does not read private chats, send outreach or approve actions. Repeating the current
    brief creates no new change fact.

    Args:
        id (UUID):
        body (BuyingSpaceBrief):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BuyingSpaceWithSessions | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: BuyingSpaceBrief,
) -> BuyingSpaceWithSessions | Error | None:
    """Update a buying space brief

     Replaces the brief of a currently accessible buying space. Company keys require an explicit space
    write grant. Does not read private chats, send outreach or approve actions. Repeating the current
    brief creates no new change fact.

    Args:
        id (UUID):
        body (BuyingSpaceBrief):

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
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: BuyingSpaceBrief,
) -> Response[BuyingSpaceWithSessions | Error]:
    """Update a buying space brief

     Replaces the brief of a currently accessible buying space. Company keys require an explicit space
    write grant. Does not read private chats, send outreach or approve actions. Repeating the current
    brief creates no new change fact.

    Args:
        id (UUID):
        body (BuyingSpaceBrief):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BuyingSpaceWithSessions | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: BuyingSpaceBrief,
) -> BuyingSpaceWithSessions | Error | None:
    """Update a buying space brief

     Replaces the brief of a currently accessible buying space. Company keys require an explicit space
    write grant. Does not read private chats, send outreach or approve actions. Repeating the current
    brief creates no new change fact.

    Args:
        id (UUID):
        body (BuyingSpaceBrief):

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
        )
    ).parsed
