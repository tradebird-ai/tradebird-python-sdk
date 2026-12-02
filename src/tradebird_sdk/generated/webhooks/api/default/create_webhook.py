from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.webhook_configuration import WebhookConfiguration
from ...models.webhook_created import WebhookCreated
from ...types import Response


def _get_kwargs(
    *,
    body: WebhookConfiguration,
    idempotency_key: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/webhooks",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | WebhookCreated:
    if response.status_code == 200:
        response_200 = WebhookCreated.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | WebhookCreated]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: WebhookConfiguration,
    idempotency_key: str,
) -> Response[Error | WebhookCreated]:
    """Create a webhook endpoint

     Register a public HTTPS receiver and choose event types from [List supported webhook
    events](#tag/webhooks/GET/workspace/webhooks/catalogue). Requires `integrations:write` and current
    administrator authority. The endpoint starts paused. Save `subscription.id` for endpoint operations
    and `handoff.id` to [check the signing-secret request](#tag/webhooks/GET/workspace/webhook-secret-
    requests/{id}). The selected administrator uses the secure browser handoff to claim the secret. A
    company API key must specify that person in `claiming_user_id`.

    Reuse the same `Idempotency-Key` and input after a lost response. Tradebird recovers the original
    endpoint and handoff, including its original expiry. Claiming a secret is a one-time action. Once
    the receiver is ready, [attach a resource](#tag/webhooks/POST/workspace/webhooks/{id}/grants), [send
    a test event](#tag/webhooks/POST/workspace/webhooks/{id}/test), and [activate the
    endpoint](#tag/webhooks/POST/workspace/webhooks/{id}/status).

    When receiving an event, verify the signature over the raw body using
    `webhook-id`, `webhook-timestamp`, and `webhook-signature`. Check the timestamp
    tolerance, deduplicate by event ID, and return a `2xx` response promptly.

    Args:
        idempotency_key (str):
        body (WebhookConfiguration):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WebhookCreated]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: WebhookConfiguration,
    idempotency_key: str,
) -> Error | WebhookCreated | None:
    """Create a webhook endpoint

     Register a public HTTPS receiver and choose event types from [List supported webhook
    events](#tag/webhooks/GET/workspace/webhooks/catalogue). Requires `integrations:write` and current
    administrator authority. The endpoint starts paused. Save `subscription.id` for endpoint operations
    and `handoff.id` to [check the signing-secret request](#tag/webhooks/GET/workspace/webhook-secret-
    requests/{id}). The selected administrator uses the secure browser handoff to claim the secret. A
    company API key must specify that person in `claiming_user_id`.

    Reuse the same `Idempotency-Key` and input after a lost response. Tradebird recovers the original
    endpoint and handoff, including its original expiry. Claiming a secret is a one-time action. Once
    the receiver is ready, [attach a resource](#tag/webhooks/POST/workspace/webhooks/{id}/grants), [send
    a test event](#tag/webhooks/POST/workspace/webhooks/{id}/test), and [activate the
    endpoint](#tag/webhooks/POST/workspace/webhooks/{id}/status).

    When receiving an event, verify the signature over the raw body using
    `webhook-id`, `webhook-timestamp`, and `webhook-signature`. Check the timestamp
    tolerance, deduplicate by event ID, and return a `2xx` response promptly.

    Args:
        idempotency_key (str):
        body (WebhookConfiguration):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WebhookCreated
    """

    return sync_detailed(
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: WebhookConfiguration,
    idempotency_key: str,
) -> Response[Error | WebhookCreated]:
    """Create a webhook endpoint

     Register a public HTTPS receiver and choose event types from [List supported webhook
    events](#tag/webhooks/GET/workspace/webhooks/catalogue). Requires `integrations:write` and current
    administrator authority. The endpoint starts paused. Save `subscription.id` for endpoint operations
    and `handoff.id` to [check the signing-secret request](#tag/webhooks/GET/workspace/webhook-secret-
    requests/{id}). The selected administrator uses the secure browser handoff to claim the secret. A
    company API key must specify that person in `claiming_user_id`.

    Reuse the same `Idempotency-Key` and input after a lost response. Tradebird recovers the original
    endpoint and handoff, including its original expiry. Claiming a secret is a one-time action. Once
    the receiver is ready, [attach a resource](#tag/webhooks/POST/workspace/webhooks/{id}/grants), [send
    a test event](#tag/webhooks/POST/workspace/webhooks/{id}/test), and [activate the
    endpoint](#tag/webhooks/POST/workspace/webhooks/{id}/status).

    When receiving an event, verify the signature over the raw body using
    `webhook-id`, `webhook-timestamp`, and `webhook-signature`. Check the timestamp
    tolerance, deduplicate by event ID, and return a `2xx` response promptly.

    Args:
        idempotency_key (str):
        body (WebhookConfiguration):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WebhookCreated]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: WebhookConfiguration,
    idempotency_key: str,
) -> Error | WebhookCreated | None:
    """Create a webhook endpoint

     Register a public HTTPS receiver and choose event types from [List supported webhook
    events](#tag/webhooks/GET/workspace/webhooks/catalogue). Requires `integrations:write` and current
    administrator authority. The endpoint starts paused. Save `subscription.id` for endpoint operations
    and `handoff.id` to [check the signing-secret request](#tag/webhooks/GET/workspace/webhook-secret-
    requests/{id}). The selected administrator uses the secure browser handoff to claim the secret. A
    company API key must specify that person in `claiming_user_id`.

    Reuse the same `Idempotency-Key` and input after a lost response. Tradebird recovers the original
    endpoint and handoff, including its original expiry. Claiming a secret is a one-time action. Once
    the receiver is ready, [attach a resource](#tag/webhooks/POST/workspace/webhooks/{id}/grants), [send
    a test event](#tag/webhooks/POST/workspace/webhooks/{id}/test), and [activate the
    endpoint](#tag/webhooks/POST/workspace/webhooks/{id}/status).

    When receiving an event, verify the signature over the raw body using
    `webhook-id`, `webhook-timestamp`, and `webhook-signature`. Check the timestamp
    tolerance, deduplicate by event ID, and return a `2xx` response promptly.

    Args:
        idempotency_key (str):
        body (WebhookConfiguration):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WebhookCreated
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
