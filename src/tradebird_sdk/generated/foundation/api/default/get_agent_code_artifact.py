from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.agent_code_artifact import AgentCodeArtifact
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    agent_id: UUID,
    artifact_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspace/agents/{agent_id}/code-artifacts/{artifact_id}".format(
            agent_id=quote(str(agent_id), safe=""),
            artifact_id=quote(str(artifact_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AgentCodeArtifact | Error:
    if response.status_code == 200:
        response_200 = AgentCodeArtifact.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AgentCodeArtifact | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    agent_id: UUID,
    artifact_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[AgentCodeArtifact | Error]:
    """Get an agent code artifact

    Args:
        agent_id (UUID):
        artifact_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentCodeArtifact | Error]
    """

    kwargs = _get_kwargs(
        agent_id=agent_id,
        artifact_id=artifact_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    agent_id: UUID,
    artifact_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> AgentCodeArtifact | Error | None:
    """Get an agent code artifact

    Args:
        agent_id (UUID):
        artifact_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentCodeArtifact | Error
    """

    return sync_detailed(
        agent_id=agent_id,
        artifact_id=artifact_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    agent_id: UUID,
    artifact_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[AgentCodeArtifact | Error]:
    """Get an agent code artifact

    Args:
        agent_id (UUID):
        artifact_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentCodeArtifact | Error]
    """

    kwargs = _get_kwargs(
        agent_id=agent_id,
        artifact_id=artifact_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    agent_id: UUID,
    artifact_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> AgentCodeArtifact | Error | None:
    """Get an agent code artifact

    Args:
        agent_id (UUID):
        artifact_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentCodeArtifact | Error
    """

    return (
        await asyncio_detailed(
            agent_id=agent_id,
            artifact_id=artifact_id,
            client=client,
        )
    ).parsed
