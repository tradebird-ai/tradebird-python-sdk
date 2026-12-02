from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.agent_revision import AgentRevision
from ...models.error import Error
from ...models.restore_agent_revision import RestoreAgentRevision
from ...types import Response


def _get_kwargs(
    agent_id: UUID,
    *,
    body: RestoreAgentRevision,
    idempotency_key: str,
    x_tenant_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    headers["X-Tenant-Id"] = x_tenant_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/agents/{agent_id}/restore".format(
            agent_id=quote(str(agent_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AgentRevision | Error:
    if response.status_code == 200:
        response_200 = AgentRevision.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AgentRevision | Error]:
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
    body: RestoreAgentRevision,
    idempotency_key: str,
    x_tenant_id: str,
) -> Response[AgentRevision | Error]:
    """Republish a previous agent revision

     Use a revision ID from [List agent revisions](#tag/build-and-publish-
    agents/GET/workspace/agents/{agent_id}/revisions) and supply the bindings for the restored
    candidate. The operation validates it and publishes a new active revision.

    Args:
        agent_id (UUID):
        idempotency_key (str):
        x_tenant_id (str):
        body (RestoreAgentRevision):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentRevision | Error]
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
    body: RestoreAgentRevision,
    idempotency_key: str,
    x_tenant_id: str,
) -> AgentRevision | Error | None:
    """Republish a previous agent revision

     Use a revision ID from [List agent revisions](#tag/build-and-publish-
    agents/GET/workspace/agents/{agent_id}/revisions) and supply the bindings for the restored
    candidate. The operation validates it and publishes a new active revision.

    Args:
        agent_id (UUID):
        idempotency_key (str):
        x_tenant_id (str):
        body (RestoreAgentRevision):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentRevision | Error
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
    body: RestoreAgentRevision,
    idempotency_key: str,
    x_tenant_id: str,
) -> Response[AgentRevision | Error]:
    """Republish a previous agent revision

     Use a revision ID from [List agent revisions](#tag/build-and-publish-
    agents/GET/workspace/agents/{agent_id}/revisions) and supply the bindings for the restored
    candidate. The operation validates it and publishes a new active revision.

    Args:
        agent_id (UUID):
        idempotency_key (str):
        x_tenant_id (str):
        body (RestoreAgentRevision):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentRevision | Error]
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
    body: RestoreAgentRevision,
    idempotency_key: str,
    x_tenant_id: str,
) -> AgentRevision | Error | None:
    """Republish a previous agent revision

     Use a revision ID from [List agent revisions](#tag/build-and-publish-
    agents/GET/workspace/agents/{agent_id}/revisions) and supply the bindings for the restored
    candidate. The operation validates it and publishes a new active revision.

    Args:
        agent_id (UUID):
        idempotency_key (str):
        x_tenant_id (str):
        body (RestoreAgentRevision):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentRevision | Error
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
