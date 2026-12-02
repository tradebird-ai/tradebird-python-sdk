from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.webhook_event_page import WebhookEventPage
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: UUID,
    *,
    cursor: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspace/webhooks/{id}/events".format(
            id=quote(str(id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | WebhookEventPage:
    if response.status_code == 200:
        response_200 = WebhookEventPage.from_dict(response.json())

        return response_200

    if response.status_code == 410:
        response_410 = Error.from_dict(response.json())

        return response_410

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | WebhookEventPage]:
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
    cursor: str | Unset = UNSET,
) -> Response[Error | WebhookEventPage]:
    """Read a webhook event feed

     Catch up on retained business events visible to the caller and endpoint. Save `next_cursor` and pass
    it as `cursor` on the next request, including after an empty page. A `410` means the cursor expired.
    Read current resource state to reconcile before starting a fresh catch-up.

    Use each event's `id` to deduplicate it. The event records what happened. The linked resource
    operation returns its current state and checks access separately.

    Args:
        id (UUID):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WebhookEventPage]
    """

    kwargs = _get_kwargs(
        id=id,
        cursor=cursor,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    cursor: str | Unset = UNSET,
) -> Error | WebhookEventPage | None:
    """Read a webhook event feed

     Catch up on retained business events visible to the caller and endpoint. Save `next_cursor` and pass
    it as `cursor` on the next request, including after an empty page. A `410` means the cursor expired.
    Read current resource state to reconcile before starting a fresh catch-up.

    Use each event's `id` to deduplicate it. The event records what happened. The linked resource
    operation returns its current state and checks access separately.

    Args:
        id (UUID):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WebhookEventPage
    """

    return sync_detailed(
        id=id,
        client=client,
        cursor=cursor,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    cursor: str | Unset = UNSET,
) -> Response[Error | WebhookEventPage]:
    """Read a webhook event feed

     Catch up on retained business events visible to the caller and endpoint. Save `next_cursor` and pass
    it as `cursor` on the next request, including after an empty page. A `410` means the cursor expired.
    Read current resource state to reconcile before starting a fresh catch-up.

    Use each event's `id` to deduplicate it. The event records what happened. The linked resource
    operation returns its current state and checks access separately.

    Args:
        id (UUID):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WebhookEventPage]
    """

    kwargs = _get_kwargs(
        id=id,
        cursor=cursor,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    cursor: str | Unset = UNSET,
) -> Error | WebhookEventPage | None:
    """Read a webhook event feed

     Catch up on retained business events visible to the caller and endpoint. Save `next_cursor` and pass
    it as `cursor` on the next request, including after an empty page. A `410` means the cursor expired.
    Read current resource state to reconcile before starting a fresh catch-up.

    Use each event's `id` to deduplicate it. The event records what happened. The linked resource
    operation returns its current state and checks access separately.

    Args:
        id (UUID):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WebhookEventPage
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            cursor=cursor,
        )
    ).parsed
