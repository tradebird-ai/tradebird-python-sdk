from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.agent_project_operation import AgentProjectOperation
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    project_id: UUID,
    agent_build_id: UUID,
    *,
    idempotency_key: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/agent-projects/{project_id}/builds/{agent_build_id}/stop".format(
            project_id=quote(str(project_id), safe=""),
            agent_build_id=quote(str(agent_build_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AgentProjectOperation | Error:
    if response.status_code == 200:
        response_200 = AgentProjectOperation.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AgentProjectOperation | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    project_id: UUID,
    agent_build_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    idempotency_key: str,
) -> Response[AgentProjectOperation | Error]:
    """Stop an agent build

     Use the operation `id` from [Build an agent project snapshot](#tag/build-and-publish-
    agents/POST/workspace/agent-projects/{project_id}/build) as `agent_build_id`. Read the returned
    operation for the state and use [Get an agent project operation](#tag/build-and-publish-
    agents/GET/workspace/agent-projects/{project_id}/operations/{operation_id}) to follow it.

    Args:
        project_id (UUID):
        agent_build_id (UUID):
        idempotency_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentProjectOperation | Error]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        agent_build_id=agent_build_id,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    project_id: UUID,
    agent_build_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    idempotency_key: str,
) -> AgentProjectOperation | Error | None:
    """Stop an agent build

     Use the operation `id` from [Build an agent project snapshot](#tag/build-and-publish-
    agents/POST/workspace/agent-projects/{project_id}/build) as `agent_build_id`. Read the returned
    operation for the state and use [Get an agent project operation](#tag/build-and-publish-
    agents/GET/workspace/agent-projects/{project_id}/operations/{operation_id}) to follow it.

    Args:
        project_id (UUID):
        agent_build_id (UUID):
        idempotency_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentProjectOperation | Error
    """

    return sync_detailed(
        project_id=project_id,
        agent_build_id=agent_build_id,
        client=client,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    project_id: UUID,
    agent_build_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    idempotency_key: str,
) -> Response[AgentProjectOperation | Error]:
    """Stop an agent build

     Use the operation `id` from [Build an agent project snapshot](#tag/build-and-publish-
    agents/POST/workspace/agent-projects/{project_id}/build) as `agent_build_id`. Read the returned
    operation for the state and use [Get an agent project operation](#tag/build-and-publish-
    agents/GET/workspace/agent-projects/{project_id}/operations/{operation_id}) to follow it.

    Args:
        project_id (UUID):
        agent_build_id (UUID):
        idempotency_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentProjectOperation | Error]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        agent_build_id=agent_build_id,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_id: UUID,
    agent_build_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    idempotency_key: str,
) -> AgentProjectOperation | Error | None:
    """Stop an agent build

     Use the operation `id` from [Build an agent project snapshot](#tag/build-and-publish-
    agents/POST/workspace/agent-projects/{project_id}/build) as `agent_build_id`. Read the returned
    operation for the state and use [Get an agent project operation](#tag/build-and-publish-
    agents/GET/workspace/agent-projects/{project_id}/operations/{operation_id}) to follow it.

    Args:
        project_id (UUID):
        agent_build_id (UUID):
        idempotency_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentProjectOperation | Error
    """

    return (
        await asyncio_detailed(
            project_id=project_id,
            agent_build_id=agent_build_id,
            client=client,
            idempotency_key=idempotency_key,
        )
    ).parsed
