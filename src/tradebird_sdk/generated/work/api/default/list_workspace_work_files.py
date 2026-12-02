from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.work_file_list import WorkFileList
from ...types import Response


def _get_kwargs(
    agent_run_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspace/agent-runs/{agent_run_id}/files".format(
            agent_run_id=quote(str(agent_run_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | WorkFileList:
    if response.status_code == 200:
        response_200 = WorkFileList.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | WorkFileList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    agent_run_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | WorkFileList]:
    """List agent run files

     Use the run ID from [Start an agent run](#tag/agent-runs/POST/workspace/agent-runs) or [List agent
    runs](#tag/agent-runs/GET/workspace/agent-runs). Pass a returned file ID to [Download an agent run
    file](#tag/agent-runs/GET/workspace/agent-runs/{agent_run_id}/files/{file_id}).

    Args:
        agent_run_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WorkFileList]
    """

    kwargs = _get_kwargs(
        agent_run_id=agent_run_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    agent_run_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Error | WorkFileList | None:
    """List agent run files

     Use the run ID from [Start an agent run](#tag/agent-runs/POST/workspace/agent-runs) or [List agent
    runs](#tag/agent-runs/GET/workspace/agent-runs). Pass a returned file ID to [Download an agent run
    file](#tag/agent-runs/GET/workspace/agent-runs/{agent_run_id}/files/{file_id}).

    Args:
        agent_run_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WorkFileList
    """

    return sync_detailed(
        agent_run_id=agent_run_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    agent_run_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | WorkFileList]:
    """List agent run files

     Use the run ID from [Start an agent run](#tag/agent-runs/POST/workspace/agent-runs) or [List agent
    runs](#tag/agent-runs/GET/workspace/agent-runs). Pass a returned file ID to [Download an agent run
    file](#tag/agent-runs/GET/workspace/agent-runs/{agent_run_id}/files/{file_id}).

    Args:
        agent_run_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WorkFileList]
    """

    kwargs = _get_kwargs(
        agent_run_id=agent_run_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    agent_run_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Error | WorkFileList | None:
    """List agent run files

     Use the run ID from [Start an agent run](#tag/agent-runs/POST/workspace/agent-runs) or [List agent
    runs](#tag/agent-runs/GET/workspace/agent-runs). Pass a returned file ID to [Download an agent run
    file](#tag/agent-runs/GET/workspace/agent-runs/{agent_run_id}/files/{file_id}).

    Args:
        agent_run_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WorkFileList
    """

    return (
        await asyncio_detailed(
            agent_run_id=agent_run_id,
            client=client,
        )
    ).parsed
