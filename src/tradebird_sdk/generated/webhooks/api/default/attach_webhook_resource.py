from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.webhook_grant import WebhookGrant
from ...models.webhook_grant_input import WebhookGrantInput
from ...types import Response


def _get_kwargs(
    id: UUID,
    *,
    body: WebhookGrantInput,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/webhooks/{id}/grants".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | WebhookGrant:
    if response.status_code == 200:
        response_200 = WebhookGrant.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | WebhookGrant]:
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
    body: WebhookGrantInput,
) -> Response[Error | WebhookGrant]:
    """Attach a resource to a webhook endpoint

     Choose a supported resource kind from [List supported webhook
    events](#tag/webhooks/GET/workspace/webhooks/catalogue) and supply the ID of a resource or
    collection you can manage. This authorizes future eligible events for the endpoint. Tradebird checks
    resource access again when delivering or exposing those events.

    Args:
        id (UUID):
        body (WebhookGrantInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WebhookGrant]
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
    body: WebhookGrantInput,
) -> Error | WebhookGrant | None:
    """Attach a resource to a webhook endpoint

     Choose a supported resource kind from [List supported webhook
    events](#tag/webhooks/GET/workspace/webhooks/catalogue) and supply the ID of a resource or
    collection you can manage. This authorizes future eligible events for the endpoint. Tradebird checks
    resource access again when delivering or exposing those events.

    Args:
        id (UUID):
        body (WebhookGrantInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WebhookGrant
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
    body: WebhookGrantInput,
) -> Response[Error | WebhookGrant]:
    """Attach a resource to a webhook endpoint

     Choose a supported resource kind from [List supported webhook
    events](#tag/webhooks/GET/workspace/webhooks/catalogue) and supply the ID of a resource or
    collection you can manage. This authorizes future eligible events for the endpoint. Tradebird checks
    resource access again when delivering or exposing those events.

    Args:
        id (UUID):
        body (WebhookGrantInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WebhookGrant]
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
    body: WebhookGrantInput,
) -> Error | WebhookGrant | None:
    """Attach a resource to a webhook endpoint

     Choose a supported resource kind from [List supported webhook
    events](#tag/webhooks/GET/workspace/webhooks/catalogue) and supply the ID of a resource or
    collection you can manage. This authorizes future eligible events for the endpoint. Tradebird checks
    resource access again when delivering or exposing those events.

    Args:
        id (UUID):
        body (WebhookGrantInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WebhookGrant
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
