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
    operation_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspace/agent-projects/{project_id}/operations/{operation_id}".format(
            project_id=quote(str(project_id), safe=""),
            operation_id=quote(str(operation_id), safe=""),
        ),
    }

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
    operation_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[AgentProjectOperation | Error]:
    """Get an agent project operation

     Read the current state of a build, test run, publication, or project deletion. Use the `project_id`
    from the project and the response `id` from the request that started the operation. For a confirmed
    publication, inspect `publication.agents` for each agent's state, message, and `revision_id` when
    published.

    Args:
        project_id (UUID):
        operation_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentProjectOperation | Error]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        operation_id=operation_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    project_id: UUID,
    operation_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> AgentProjectOperation | Error | None:
    """Get an agent project operation

     Read the current state of a build, test run, publication, or project deletion. Use the `project_id`
    from the project and the response `id` from the request that started the operation. For a confirmed
    publication, inspect `publication.agents` for each agent's state, message, and `revision_id` when
    published.

    Args:
        project_id (UUID):
        operation_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentProjectOperation | Error
    """

    return sync_detailed(
        project_id=project_id,
        operation_id=operation_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    project_id: UUID,
    operation_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[AgentProjectOperation | Error]:
    """Get an agent project operation

     Read the current state of a build, test run, publication, or project deletion. Use the `project_id`
    from the project and the response `id` from the request that started the operation. For a confirmed
    publication, inspect `publication.agents` for each agent's state, message, and `revision_id` when
    published.

    Args:
        project_id (UUID):
        operation_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentProjectOperation | Error]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        operation_id=operation_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_id: UUID,
    operation_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> AgentProjectOperation | Error | None:
    """Get an agent project operation

     Read the current state of a build, test run, publication, or project deletion. Use the `project_id`
    from the project and the response `id` from the request that started the operation. For a confirmed
    publication, inspect `publication.agents` for each agent's state, message, and `revision_id` when
    published.

    Args:
        project_id (UUID):
        operation_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentProjectOperation | Error
    """

    return (
        await asyncio_detailed(
            project_id=project_id,
            operation_id=operation_id,
            client=client,
        )
    ).parsed
