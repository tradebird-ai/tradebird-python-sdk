from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.agent_knowledge_read import AgentKnowledgeRead
from ...models.agent_knowledge_result import AgentKnowledgeResult
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    agent_id: UUID,
    revision_id: UUID,
    *,
    body: AgentKnowledgeRead,
    x_tenant_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Tenant-Id"] = x_tenant_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/agents/{agent_id}/revisions/{revision_id}/knowledge/read".format(
            agent_id=quote(str(agent_id), safe=""),
            revision_id=quote(str(revision_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AgentKnowledgeResult | Error:
    if response.status_code == 200:
        response_200 = AgentKnowledgeResult.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AgentKnowledgeResult | Error]:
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
    body: AgentKnowledgeRead,
    x_tenant_id: str,
) -> Response[AgentKnowledgeResult | Error]:
    """Read knowledge available to an agent revision

     Use the agent and revision IDs for the exact published or test revision you need. The response is
    limited to knowledge the caller may read through that revision.

    Args:
        agent_id (UUID):
        revision_id (UUID):
        x_tenant_id (str):
        body (AgentKnowledgeRead): Authoring preview reads one binding from the stored revision.
            Omitting query reads bounded content; query performs authorized hybrid retrieval over that
            exact ready version.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentKnowledgeResult | Error]
    """

    kwargs = _get_kwargs(
        agent_id=agent_id,
        revision_id=revision_id,
        body=body,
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
    body: AgentKnowledgeRead,
    x_tenant_id: str,
) -> AgentKnowledgeResult | Error | None:
    """Read knowledge available to an agent revision

     Use the agent and revision IDs for the exact published or test revision you need. The response is
    limited to knowledge the caller may read through that revision.

    Args:
        agent_id (UUID):
        revision_id (UUID):
        x_tenant_id (str):
        body (AgentKnowledgeRead): Authoring preview reads one binding from the stored revision.
            Omitting query reads bounded content; query performs authorized hybrid retrieval over that
            exact ready version.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentKnowledgeResult | Error
    """

    return sync_detailed(
        agent_id=agent_id,
        revision_id=revision_id,
        client=client,
        body=body,
        x_tenant_id=x_tenant_id,
    ).parsed


async def asyncio_detailed(
    agent_id: UUID,
    revision_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: AgentKnowledgeRead,
    x_tenant_id: str,
) -> Response[AgentKnowledgeResult | Error]:
    """Read knowledge available to an agent revision

     Use the agent and revision IDs for the exact published or test revision you need. The response is
    limited to knowledge the caller may read through that revision.

    Args:
        agent_id (UUID):
        revision_id (UUID):
        x_tenant_id (str):
        body (AgentKnowledgeRead): Authoring preview reads one binding from the stored revision.
            Omitting query reads bounded content; query performs authorized hybrid retrieval over that
            exact ready version.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentKnowledgeResult | Error]
    """

    kwargs = _get_kwargs(
        agent_id=agent_id,
        revision_id=revision_id,
        body=body,
        x_tenant_id=x_tenant_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    agent_id: UUID,
    revision_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: AgentKnowledgeRead,
    x_tenant_id: str,
) -> AgentKnowledgeResult | Error | None:
    """Read knowledge available to an agent revision

     Use the agent and revision IDs for the exact published or test revision you need. The response is
    limited to knowledge the caller may read through that revision.

    Args:
        agent_id (UUID):
        revision_id (UUID):
        x_tenant_id (str):
        body (AgentKnowledgeRead): Authoring preview reads one binding from the stored revision.
            Omitting query reads bounded content; query performs authorized hybrid retrieval over that
            exact ready version.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentKnowledgeResult | Error
    """

    return (
        await asyncio_detailed(
            agent_id=agent_id,
            revision_id=revision_id,
            client=client,
            body=body,
            x_tenant_id=x_tenant_id,
        )
    ).parsed
