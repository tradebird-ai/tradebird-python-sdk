from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.webhook_delivery import WebhookDelivery
from ...models.webhook_replay import WebhookReplay
from ...types import Response


def _get_kwargs(
    id: UUID,
    delivery_id: UUID,
    *,
    body: WebhookReplay,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/webhooks/{id}/deliveries/{delivery_id}/redeliver".format(
            id=quote(str(id), safe=""),
            delivery_id=quote(str(delivery_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | WebhookDelivery:
    if response.status_code == 200:
        response_200 = WebhookDelivery.from_dict(response.json())

        return response_200

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())

        return response_409

    if response.status_code == 410:
        response_410 = Error.from_dict(response.json())

        return response_410

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | WebhookDelivery]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    delivery_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: WebhookReplay,
) -> Response[Error | WebhookDelivery]:
    """Replay a webhook delivery

     Queue another attempt for a retained event using the delivery `id` from [List webhook
    deliveries](#tag/webhooks/GET/workspace/webhooks/{id}/deliveries). Replay preserves the event ID and
    body. A delivery already pending or sending returns `409`. An expired event returns `410`.

    After a lost response, reuse the same body `request_key` for that delivery. Tradebird returns the
    current delivery. Follow [List attempts for a webhook
    delivery](#tag/webhooks/GET/workspace/webhooks/{id}/deliveries/{delivery_id}/attempts) for the
    outcome.

    Args:
        id (UUID):
        delivery_id (UUID):
        body (WebhookReplay):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WebhookDelivery]
    """

    kwargs = _get_kwargs(
        id=id,
        delivery_id=delivery_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    delivery_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: WebhookReplay,
) -> Error | WebhookDelivery | None:
    """Replay a webhook delivery

     Queue another attempt for a retained event using the delivery `id` from [List webhook
    deliveries](#tag/webhooks/GET/workspace/webhooks/{id}/deliveries). Replay preserves the event ID and
    body. A delivery already pending or sending returns `409`. An expired event returns `410`.

    After a lost response, reuse the same body `request_key` for that delivery. Tradebird returns the
    current delivery. Follow [List attempts for a webhook
    delivery](#tag/webhooks/GET/workspace/webhooks/{id}/deliveries/{delivery_id}/attempts) for the
    outcome.

    Args:
        id (UUID):
        delivery_id (UUID):
        body (WebhookReplay):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WebhookDelivery
    """

    return sync_detailed(
        id=id,
        delivery_id=delivery_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    delivery_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: WebhookReplay,
) -> Response[Error | WebhookDelivery]:
    """Replay a webhook delivery

     Queue another attempt for a retained event using the delivery `id` from [List webhook
    deliveries](#tag/webhooks/GET/workspace/webhooks/{id}/deliveries). Replay preserves the event ID and
    body. A delivery already pending or sending returns `409`. An expired event returns `410`.

    After a lost response, reuse the same body `request_key` for that delivery. Tradebird returns the
    current delivery. Follow [List attempts for a webhook
    delivery](#tag/webhooks/GET/workspace/webhooks/{id}/deliveries/{delivery_id}/attempts) for the
    outcome.

    Args:
        id (UUID):
        delivery_id (UUID):
        body (WebhookReplay):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WebhookDelivery]
    """

    kwargs = _get_kwargs(
        id=id,
        delivery_id=delivery_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    delivery_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: WebhookReplay,
) -> Error | WebhookDelivery | None:
    """Replay a webhook delivery

     Queue another attempt for a retained event using the delivery `id` from [List webhook
    deliveries](#tag/webhooks/GET/workspace/webhooks/{id}/deliveries). Replay preserves the event ID and
    body. A delivery already pending or sending returns `409`. An expired event returns `410`.

    After a lost response, reuse the same body `request_key` for that delivery. Tradebird returns the
    current delivery. Follow [List attempts for a webhook
    delivery](#tag/webhooks/GET/workspace/webhooks/{id}/deliveries/{delivery_id}/attempts) for the
    outcome.

    Args:
        id (UUID):
        delivery_id (UUID):
        body (WebhookReplay):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WebhookDelivery
    """

    return (
        await asyncio_detailed(
            id=id,
            delivery_id=delivery_id,
            client=client,
            body=body,
        )
    ).parsed
