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
    *,
    body: WebhookReplay,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/webhooks/{id}/test".format(
            id=quote(str(id), safe=""),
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
    *,
    client: AuthenticatedClient | Client,
    body: WebhookReplay,
) -> Response[Error | WebhookDelivery]:
    """Send a webhook test event

     Queue a synthetic delivery so you can verify your receiver and signing setup. Use the returned
    delivery `id` to [inspect delivery
    attempts](#tag/webhooks/GET/workspace/webhooks/{id}/deliveries/{delivery_id}/attempts). Test
    deliveries appear in delivery history. Business event feeds contain business activity.

    Reuse the same body `request_key` after an uncertain response to recover the test delivery for the
    same endpoint configuration.

    Args:
        id (UUID):
        body (WebhookReplay):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WebhookDelivery]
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
    body: WebhookReplay,
) -> Error | WebhookDelivery | None:
    """Send a webhook test event

     Queue a synthetic delivery so you can verify your receiver and signing setup. Use the returned
    delivery `id` to [inspect delivery
    attempts](#tag/webhooks/GET/workspace/webhooks/{id}/deliveries/{delivery_id}/attempts). Test
    deliveries appear in delivery history. Business event feeds contain business activity.

    Reuse the same body `request_key` after an uncertain response to recover the test delivery for the
    same endpoint configuration.

    Args:
        id (UUID):
        body (WebhookReplay):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WebhookDelivery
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
    body: WebhookReplay,
) -> Response[Error | WebhookDelivery]:
    """Send a webhook test event

     Queue a synthetic delivery so you can verify your receiver and signing setup. Use the returned
    delivery `id` to [inspect delivery
    attempts](#tag/webhooks/GET/workspace/webhooks/{id}/deliveries/{delivery_id}/attempts). Test
    deliveries appear in delivery history. Business event feeds contain business activity.

    Reuse the same body `request_key` after an uncertain response to recover the test delivery for the
    same endpoint configuration.

    Args:
        id (UUID):
        body (WebhookReplay):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WebhookDelivery]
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
    body: WebhookReplay,
) -> Error | WebhookDelivery | None:
    """Send a webhook test event

     Queue a synthetic delivery so you can verify your receiver and signing setup. Use the returned
    delivery `id` to [inspect delivery
    attempts](#tag/webhooks/GET/workspace/webhooks/{id}/deliveries/{delivery_id}/attempts). Test
    deliveries appear in delivery history. Business event feeds contain business activity.

    Reuse the same body `request_key` after an uncertain response to recover the test delivery for the
    same endpoint configuration.

    Args:
        id (UUID):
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
            client=client,
            body=body,
        )
    ).parsed
