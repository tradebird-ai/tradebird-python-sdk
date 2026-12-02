from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.work_approval import WorkApproval
from ...types import Response


def _get_kwargs(
    agent_run_id: UUID,
    request_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspace/agent-runs/{agent_run_id}/approvals/{request_id}".format(
            agent_run_id=quote(str(agent_run_id), safe=""),
            request_id=quote(str(request_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | WorkApproval:
    if response.status_code == 200:
        response_200 = WorkApproval.from_dict(response.json())

        return response_200

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | WorkApproval]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    agent_run_id: UUID,
    request_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | WorkApproval]:
    """Get an agent run approval request

     Read the exact proposed action, including its `destination` and `arguments`, as the assigned
    reviewer with `agents:read`. Use the IDs from [List agent run approval requests](#tag/agent-
    runs/GET/workspace/approvals) or the approval in [Get an agent run](#tag/agent-
    runs/GET/workspace/agent-runs/{agent_run_id}). Once you have reviewed the action, [approve or
    decline it](#tag/agent-runs/POST/workspace/agent-runs/{agent_run_id}/approvals/{request_id}).

    Args:
        agent_run_id (UUID):
        request_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WorkApproval]
    """

    kwargs = _get_kwargs(
        agent_run_id=agent_run_id,
        request_id=request_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    agent_run_id: UUID,
    request_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Error | WorkApproval | None:
    """Get an agent run approval request

     Read the exact proposed action, including its `destination` and `arguments`, as the assigned
    reviewer with `agents:read`. Use the IDs from [List agent run approval requests](#tag/agent-
    runs/GET/workspace/approvals) or the approval in [Get an agent run](#tag/agent-
    runs/GET/workspace/agent-runs/{agent_run_id}). Once you have reviewed the action, [approve or
    decline it](#tag/agent-runs/POST/workspace/agent-runs/{agent_run_id}/approvals/{request_id}).

    Args:
        agent_run_id (UUID):
        request_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WorkApproval
    """

    return sync_detailed(
        agent_run_id=agent_run_id,
        request_id=request_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    agent_run_id: UUID,
    request_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | WorkApproval]:
    """Get an agent run approval request

     Read the exact proposed action, including its `destination` and `arguments`, as the assigned
    reviewer with `agents:read`. Use the IDs from [List agent run approval requests](#tag/agent-
    runs/GET/workspace/approvals) or the approval in [Get an agent run](#tag/agent-
    runs/GET/workspace/agent-runs/{agent_run_id}). Once you have reviewed the action, [approve or
    decline it](#tag/agent-runs/POST/workspace/agent-runs/{agent_run_id}/approvals/{request_id}).

    Args:
        agent_run_id (UUID):
        request_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WorkApproval]
    """

    kwargs = _get_kwargs(
        agent_run_id=agent_run_id,
        request_id=request_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    agent_run_id: UUID,
    request_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Error | WorkApproval | None:
    """Get an agent run approval request

     Read the exact proposed action, including its `destination` and `arguments`, as the assigned
    reviewer with `agents:read`. Use the IDs from [List agent run approval requests](#tag/agent-
    runs/GET/workspace/approvals) or the approval in [Get an agent run](#tag/agent-
    runs/GET/workspace/agent-runs/{agent_run_id}). Once you have reviewed the action, [approve or
    decline it](#tag/agent-runs/POST/workspace/agent-runs/{agent_run_id}/approvals/{request_id}).

    Args:
        agent_run_id (UUID):
        request_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WorkApproval
    """

    return (
        await asyncio_detailed(
            agent_run_id=agent_run_id,
            request_id=request_id,
            client=client,
        )
    ).parsed
