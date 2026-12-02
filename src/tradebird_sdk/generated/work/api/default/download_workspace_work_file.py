from http import HTTPStatus
from io import BytesIO
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...types import File, Response


def _get_kwargs(
    agent_run_id: UUID,
    file_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspace/agent-runs/{agent_run_id}/files/{file_id}".format(
            agent_run_id=quote(str(agent_run_id), safe=""),
            file_id=quote(str(file_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | File:
    if response.status_code == 200:
        response_200 = File(payload=BytesIO(response.content))

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | File]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    agent_run_id: UUID,
    file_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | File]:
    """Download an agent run file

     Use a file ID from [List agent run files](#tag/agent-runs/GET/workspace/agent-
    runs/{agent_run_id}/files) and the ID of the same run.

    Args:
        agent_run_id (UUID):
        file_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | File]
    """

    kwargs = _get_kwargs(
        agent_run_id=agent_run_id,
        file_id=file_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    agent_run_id: UUID,
    file_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Error | File | None:
    """Download an agent run file

     Use a file ID from [List agent run files](#tag/agent-runs/GET/workspace/agent-
    runs/{agent_run_id}/files) and the ID of the same run.

    Args:
        agent_run_id (UUID):
        file_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | File
    """

    return sync_detailed(
        agent_run_id=agent_run_id,
        file_id=file_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    agent_run_id: UUID,
    file_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | File]:
    """Download an agent run file

     Use a file ID from [List agent run files](#tag/agent-runs/GET/workspace/agent-
    runs/{agent_run_id}/files) and the ID of the same run.

    Args:
        agent_run_id (UUID):
        file_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | File]
    """

    kwargs = _get_kwargs(
        agent_run_id=agent_run_id,
        file_id=file_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    agent_run_id: UUID,
    file_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Error | File | None:
    """Download an agent run file

     Use a file ID from [List agent run files](#tag/agent-runs/GET/workspace/agent-
    runs/{agent_run_id}/files) and the ID of the same run.

    Args:
        agent_run_id (UUID):
        file_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | File
    """

    return (
        await asyncio_detailed(
            agent_run_id=agent_run_id,
            file_id=file_id,
            client=client,
        )
    ).parsed
