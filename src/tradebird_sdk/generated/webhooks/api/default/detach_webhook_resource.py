from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.webhook_result import WebhookResult
from ...types import Response


def _get_kwargs(
    id: UUID,
    grant_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/api/v1/workspace/webhooks/{id}/grants/{grant_id}".format(
            id=quote(str(id), safe=""),
            grant_id=quote(str(grant_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | WebhookResult:
    if response.status_code == 200:
        response_200 = WebhookResult.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | WebhookResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    grant_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | WebhookResult]:
    """Detach a resource from a webhook endpoint

     Use the attachment `id` from [List webhook resource
    attachments](#tag/webhooks/GET/workspace/webhooks/{id}/grants) as `grant_id`. Detaching ends
    eligibility through that attachment.

    Args:
        id (UUID):
        grant_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WebhookResult]
    """

    kwargs = _get_kwargs(
        id=id,
        grant_id=grant_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    grant_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Error | WebhookResult | None:
    """Detach a resource from a webhook endpoint

     Use the attachment `id` from [List webhook resource
    attachments](#tag/webhooks/GET/workspace/webhooks/{id}/grants) as `grant_id`. Detaching ends
    eligibility through that attachment.

    Args:
        id (UUID):
        grant_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WebhookResult
    """

    return sync_detailed(
        id=id,
        grant_id=grant_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    grant_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | WebhookResult]:
    """Detach a resource from a webhook endpoint

     Use the attachment `id` from [List webhook resource
    attachments](#tag/webhooks/GET/workspace/webhooks/{id}/grants) as `grant_id`. Detaching ends
    eligibility through that attachment.

    Args:
        id (UUID):
        grant_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WebhookResult]
    """

    kwargs = _get_kwargs(
        id=id,
        grant_id=grant_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    grant_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Error | WebhookResult | None:
    """Detach a resource from a webhook endpoint

     Use the attachment `id` from [List webhook resource
    attachments](#tag/webhooks/GET/workspace/webhooks/{id}/grants) as `grant_id`. Detaching ends
    eligibility through that attachment.

    Args:
        id (UUID):
        grant_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WebhookResult
    """

    return (
        await asyncio_detailed(
            id=id,
            grant_id=grant_id,
            client=client,
        )
    ).parsed
