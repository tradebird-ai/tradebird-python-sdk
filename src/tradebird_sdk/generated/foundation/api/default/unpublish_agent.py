from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.unpublish_agent import UnpublishAgent
from ...types import Response


def _get_kwargs(
    agent_id: UUID,
    *,
    body: UnpublishAgent,
    idempotency_key: str,
    x_tenant_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    headers["X-Tenant-Id"] = x_tenant_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/agents/{agent_id}/unpublish".format(
            agent_id=quote(str(agent_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | Error:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    agent_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: UnpublishAgent,
    idempotency_key: str,
    x_tenant_id: str,
) -> Response[Any | Error]:
    """Unpublish an agent

     Stop new invocations of the expected published revision. Existing runs, source and revision history
    are preserved. Reuse the same request key and revision after a lost response. A replay never
    unpublishes a later revision.

    Args:
        agent_id (UUID):
        idempotency_key (str):
        x_tenant_id (str):
        body (UnpublishAgent):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        agent_id=agent_id,
        body=body,
        idempotency_key=idempotency_key,
        x_tenant_id=x_tenant_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    agent_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: UnpublishAgent,
    idempotency_key: str,
    x_tenant_id: str,
) -> Any | Error | None:
    """Unpublish an agent

     Stop new invocations of the expected published revision. Existing runs, source and revision history
    are preserved. Reuse the same request key and revision after a lost response. A replay never
    unpublishes a later revision.

    Args:
        agent_id (UUID):
        idempotency_key (str):
        x_tenant_id (str):
        body (UnpublishAgent):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return sync_detailed(
        agent_id=agent_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
        x_tenant_id=x_tenant_id,
    ).parsed


async def asyncio_detailed(
    agent_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: UnpublishAgent,
    idempotency_key: str,
    x_tenant_id: str,
) -> Response[Any | Error]:
    """Unpublish an agent

     Stop new invocations of the expected published revision. Existing runs, source and revision history
    are preserved. Reuse the same request key and revision after a lost response. A replay never
    unpublishes a later revision.

    Args:
        agent_id (UUID):
        idempotency_key (str):
        x_tenant_id (str):
        body (UnpublishAgent):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        agent_id=agent_id,
        body=body,
        idempotency_key=idempotency_key,
        x_tenant_id=x_tenant_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    agent_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: UnpublishAgent,
    idempotency_key: str,
    x_tenant_id: str,
) -> Any | Error | None:
    """Unpublish an agent

     Stop new invocations of the expected published revision. Existing runs, source and revision history
    are preserved. Reuse the same request key and revision after a lost response. A replay never
    unpublishes a later revision.

    Args:
        agent_id (UUID):
        idempotency_key (str):
        x_tenant_id (str):
        body (UnpublishAgent):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return (
        await asyncio_detailed(
            agent_id=agent_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            x_tenant_id=x_tenant_id,
        )
    ).parsed
