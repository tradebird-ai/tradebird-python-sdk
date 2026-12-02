from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.webhook_secret_request import WebhookSecretRequest
from ...types import Response


def _get_kwargs(
    id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspace/webhook-secret-requests/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | WebhookSecretRequest:
    if response.status_code == 200:
        response_200 = WebhookSecretRequest.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | WebhookSecretRequest]:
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
) -> Response[Error | WebhookSecretRequest]:
    """Get a webhook signing-secret request

     Use `handoff.id` from [Create a webhook endpoint](#tag/webhooks/POST/workspace/webhooks) or [Request
    webhook secret rotation](#tag/webhooks/POST/workspace/webhooks/{id}/rotate). Read the handoff's
    status and expiry with the original credential or as its selected recipient. The signing secret is
    revealed only to the authorized recipient through the secure browser handoff.

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WebhookSecretRequest]
    """

    kwargs = _get_kwargs(
        id=id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Error | WebhookSecretRequest | None:
    """Get a webhook signing-secret request

     Use `handoff.id` from [Create a webhook endpoint](#tag/webhooks/POST/workspace/webhooks) or [Request
    webhook secret rotation](#tag/webhooks/POST/workspace/webhooks/{id}/rotate). Read the handoff's
    status and expiry with the original credential or as its selected recipient. The signing secret is
    revealed only to the authorized recipient through the secure browser handoff.

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WebhookSecretRequest
    """

    return sync_detailed(
        id=id,
        client=client,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | WebhookSecretRequest]:
    """Get a webhook signing-secret request

     Use `handoff.id` from [Create a webhook endpoint](#tag/webhooks/POST/workspace/webhooks) or [Request
    webhook secret rotation](#tag/webhooks/POST/workspace/webhooks/{id}/rotate). Read the handoff's
    status and expiry with the original credential or as its selected recipient. The signing secret is
    revealed only to the authorized recipient through the secure browser handoff.

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WebhookSecretRequest]
    """

    kwargs = _get_kwargs(
        id=id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Error | WebhookSecretRequest | None:
    """Get a webhook signing-secret request

     Use `handoff.id` from [Create a webhook endpoint](#tag/webhooks/POST/workspace/webhooks) or [Request
    webhook secret rotation](#tag/webhooks/POST/workspace/webhooks/{id}/rotate). Read the handoff's
    status and expiry with the original credential or as its selected recipient. The signing secret is
    revealed only to the authorized recipient through the secure browser handoff.

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WebhookSecretRequest
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
        )
    ).parsed
