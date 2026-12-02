from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.webhook_delivery_list import WebhookDeliveryList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: UUID,
    *,
    before: UUID | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_before: str | Unset = UNSET
    if not isinstance(before, Unset):
        json_before = str(before)
    params["before"] = json_before

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspace/webhooks/{id}/deliveries".format(
            id=quote(str(id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | WebhookDeliveryList:
    if response.status_code == 200:
        response_200 = WebhookDeliveryList.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | WebhookDeliveryList]:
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
    before: UUID | Unset = UNSET,
) -> Response[Error | WebhookDeliveryList]:
    """List webhook deliveries

     See whether each event delivery is pending, sending, delivered, failed, or cancelled. Use its `id`
    as `delivery_id` to [inspect
    attempts](#tag/webhooks/GET/workspace/webhooks/{id}/deliveries/{delivery_id}/attempts) or [request
    another attempt](#tag/webhooks/POST/workspace/webhooks/{id}/deliveries/{delivery_id}/redeliver).
    Pass `next_before` as `before` when present.

    Tradebird automatically retries transport failures, `408`, `429`, and `5xx`
    responses for up to three days from the event. A manual replay schedules
    one attempt for a retained event.

    Args:
        id (UUID):
        before (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WebhookDeliveryList]
    """

    kwargs = _get_kwargs(
        id=id,
        before=before,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    before: UUID | Unset = UNSET,
) -> Error | WebhookDeliveryList | None:
    """List webhook deliveries

     See whether each event delivery is pending, sending, delivered, failed, or cancelled. Use its `id`
    as `delivery_id` to [inspect
    attempts](#tag/webhooks/GET/workspace/webhooks/{id}/deliveries/{delivery_id}/attempts) or [request
    another attempt](#tag/webhooks/POST/workspace/webhooks/{id}/deliveries/{delivery_id}/redeliver).
    Pass `next_before` as `before` when present.

    Tradebird automatically retries transport failures, `408`, `429`, and `5xx`
    responses for up to three days from the event. A manual replay schedules
    one attempt for a retained event.

    Args:
        id (UUID):
        before (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WebhookDeliveryList
    """

    return sync_detailed(
        id=id,
        client=client,
        before=before,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    before: UUID | Unset = UNSET,
) -> Response[Error | WebhookDeliveryList]:
    """List webhook deliveries

     See whether each event delivery is pending, sending, delivered, failed, or cancelled. Use its `id`
    as `delivery_id` to [inspect
    attempts](#tag/webhooks/GET/workspace/webhooks/{id}/deliveries/{delivery_id}/attempts) or [request
    another attempt](#tag/webhooks/POST/workspace/webhooks/{id}/deliveries/{delivery_id}/redeliver).
    Pass `next_before` as `before` when present.

    Tradebird automatically retries transport failures, `408`, `429`, and `5xx`
    responses for up to three days from the event. A manual replay schedules
    one attempt for a retained event.

    Args:
        id (UUID):
        before (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WebhookDeliveryList]
    """

    kwargs = _get_kwargs(
        id=id,
        before=before,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    before: UUID | Unset = UNSET,
) -> Error | WebhookDeliveryList | None:
    """List webhook deliveries

     See whether each event delivery is pending, sending, delivered, failed, or cancelled. Use its `id`
    as `delivery_id` to [inspect
    attempts](#tag/webhooks/GET/workspace/webhooks/{id}/deliveries/{delivery_id}/attempts) or [request
    another attempt](#tag/webhooks/POST/workspace/webhooks/{id}/deliveries/{delivery_id}/redeliver).
    Pass `next_before` as `before` when present.

    Tradebird automatically retries transport failures, `408`, `429`, and `5xx`
    responses for up to three days from the event. A manual replay schedules
    one attempt for a retained event.

    Args:
        id (UUID):
        before (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WebhookDeliveryList
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            before=before,
        )
    ).parsed
