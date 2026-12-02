from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.agent_revision import AgentRevision
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    agent_id: UUID,
    revision_id: UUID,
    *,
    x_tenant_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Tenant-Id"] = x_tenant_id

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspace/agents/{agent_id}/revisions/{revision_id}".format(
            agent_id=quote(str(agent_id), safe=""),
            revision_id=quote(str(revision_id), safe=""),
        ),
    }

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
    revision_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_tenant_id: str,
) -> Response[AgentRevision | Error]:
    """Get an agent revision

     Use `agent_id` and a revision ID from [List agent revisions](#tag/build-and-publish-
    agents/GET/workspace/agents/{agent_id}/revisions) or [Publish an agent revision](#tag/build-and-
    publish-agents/POST/workspace/agents/{agent_id}/publish) to fetch the exact revision.

    Args:
        agent_id (UUID):
        revision_id (UUID):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentRevision | Error]
    """

    kwargs = _get_kwargs(
        agent_id=agent_id,
        revision_id=revision_id,
        x_tenant_id=x_tenant_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    agent_id: UUID,
    revision_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_tenant_id: str,
) -> AgentRevision | Error | None:
    """Get an agent revision

     Use `agent_id` and a revision ID from [List agent revisions](#tag/build-and-publish-
    agents/GET/workspace/agents/{agent_id}/revisions) or [Publish an agent revision](#tag/build-and-
    publish-agents/POST/workspace/agents/{agent_id}/publish) to fetch the exact revision.

    Args:
        agent_id (UUID):
        revision_id (UUID):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentRevision | Error
    """

    return sync_detailed(
        agent_id=agent_id,
        revision_id=revision_id,
        client=client,
        x_tenant_id=x_tenant_id,
    ).parsed


async def asyncio_detailed(
    agent_id: UUID,
    revision_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_tenant_id: str,
) -> Response[AgentRevision | Error]:
    """Get an agent revision

     Use `agent_id` and a revision ID from [List agent revisions](#tag/build-and-publish-
    agents/GET/workspace/agents/{agent_id}/revisions) or [Publish an agent revision](#tag/build-and-
    publish-agents/POST/workspace/agents/{agent_id}/publish) to fetch the exact revision.

    Args:
        agent_id (UUID):
        revision_id (UUID):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentRevision | Error]
    """

    kwargs = _get_kwargs(
        agent_id=agent_id,
        revision_id=revision_id,
        x_tenant_id=x_tenant_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    agent_id: UUID,
    revision_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_tenant_id: str,
) -> AgentRevision | Error | None:
    """Get an agent revision

     Use `agent_id` and a revision ID from [List agent revisions](#tag/build-and-publish-
    agents/GET/workspace/agents/{agent_id}/revisions) or [Publish an agent revision](#tag/build-and-
    publish-agents/POST/workspace/agents/{agent_id}/publish) to fetch the exact revision.

    Args:
        agent_id (UUID):
        revision_id (UUID):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentRevision | Error
    """

    return (
        await asyncio_detailed(
            agent_id=agent_id,
            revision_id=revision_id,
            client=client,
            x_tenant_id=x_tenant_id,
        )
    ).parsed
