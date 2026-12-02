from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.agent_identity import AgentIdentity
from ...models.create_agent_identity import CreateAgentIdentity
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    *,
    body: CreateAgentIdentity,
    idempotency_key: str,
    x_tenant_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    headers["X-Tenant-Id"] = x_tenant_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/agent-identities",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AgentIdentity | Error:
    if response.status_code == 200:
        response_200 = AgentIdentity.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AgentIdentity | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateAgentIdentity,
    idempotency_key: str,
    x_tenant_id: str,
) -> Response[AgentIdentity | Error]:
    """Create an agent

     Create the workspace agent identity. Use its `id` to save a draft, prepare a test, or publish a
    revision.

    Args:
        idempotency_key (str):
        x_tenant_id (str):
        body (CreateAgentIdentity):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentIdentity | Error]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
        x_tenant_id=x_tenant_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: CreateAgentIdentity,
    idempotency_key: str,
    x_tenant_id: str,
) -> AgentIdentity | Error | None:
    """Create an agent

     Create the workspace agent identity. Use its `id` to save a draft, prepare a test, or publish a
    revision.

    Args:
        idempotency_key (str):
        x_tenant_id (str):
        body (CreateAgentIdentity):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentIdentity | Error
    """

    return sync_detailed(
        client=client,
        body=body,
        idempotency_key=idempotency_key,
        x_tenant_id=x_tenant_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateAgentIdentity,
    idempotency_key: str,
    x_tenant_id: str,
) -> Response[AgentIdentity | Error]:
    """Create an agent

     Create the workspace agent identity. Use its `id` to save a draft, prepare a test, or publish a
    revision.

    Args:
        idempotency_key (str):
        x_tenant_id (str):
        body (CreateAgentIdentity):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentIdentity | Error]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
        x_tenant_id=x_tenant_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: CreateAgentIdentity,
    idempotency_key: str,
    x_tenant_id: str,
) -> AgentIdentity | Error | None:
    """Create an agent

     Create the workspace agent identity. Use its `id` to save a draft, prepare a test, or publish a
    revision.

    Args:
        idempotency_key (str):
        x_tenant_id (str):
        body (CreateAgentIdentity):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentIdentity | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            x_tenant_id=x_tenant_id,
        )
    ).parsed
