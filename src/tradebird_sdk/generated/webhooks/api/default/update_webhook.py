from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.webhook_configuration import WebhookConfiguration
from ...models.webhook_subscription import WebhookSubscription
from ...types import Response


def _get_kwargs(
    id: UUID,
    *,
    body: WebhookConfiguration,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/workspace/webhooks/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | WebhookSubscription:
    if response.status_code == 200:
        response_200 = WebhookSubscription.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | WebhookSubscription]:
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
    body: WebhookConfiguration,
) -> Response[Error | WebhookSubscription]:
    """Update a webhook endpoint

     Replace the endpoint configuration. Changing its receiver URL pauses it, invalidates signing
    material, and requires new resource attachments. Complete setup for the new URL before resuming
    delivery.

    Args:
        id (UUID):
        body (WebhookConfiguration):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WebhookSubscription]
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
    body: WebhookConfiguration,
) -> Error | WebhookSubscription | None:
    """Update a webhook endpoint

     Replace the endpoint configuration. Changing its receiver URL pauses it, invalidates signing
    material, and requires new resource attachments. Complete setup for the new URL before resuming
    delivery.

    Args:
        id (UUID):
        body (WebhookConfiguration):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WebhookSubscription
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
    body: WebhookConfiguration,
) -> Response[Error | WebhookSubscription]:
    """Update a webhook endpoint

     Replace the endpoint configuration. Changing its receiver URL pauses it, invalidates signing
    material, and requires new resource attachments. Complete setup for the new URL before resuming
    delivery.

    Args:
        id (UUID):
        body (WebhookConfiguration):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WebhookSubscription]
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
    body: WebhookConfiguration,
) -> Error | WebhookSubscription | None:
    """Update a webhook endpoint

     Replace the endpoint configuration. Changing its receiver URL pauses it, invalidates signing
    material, and requires new resource attachments. Complete setup for the new URL before resuming
    delivery.

    Args:
        id (UUID):
        body (WebhookConfiguration):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WebhookSubscription
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
