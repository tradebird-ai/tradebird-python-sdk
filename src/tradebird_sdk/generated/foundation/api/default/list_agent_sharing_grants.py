from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.agent_sharing_grant_list import AgentSharingGrantList
from ...models.error import Error
from ...types import UNSET, Response


def _get_kwargs(
    agent_id: UUID,
    *,
    session_id: UUID,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_session_id = str(session_id)
    params["session_id"] = json_session_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspace/agents/{agent_id}/sharing/grants".format(
            agent_id=quote(str(agent_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AgentSharingGrantList | Error:
    if response.status_code == 200:
        response_200 = AgentSharingGrantList.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AgentSharingGrantList | Error]:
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
    session_id: UUID,
) -> Response[AgentSharingGrantList | Error]:
    """List agent sharing approvals

     Human agent managers with current access to this buyer conversation can inspect exact sharing
    grants. A notification recipient is not automatically authorized.

    Args:
        agent_id (UUID):
        session_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentSharingGrantList | Error]
    """

    kwargs = _get_kwargs(
        agent_id=agent_id,
        session_id=session_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    agent_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    session_id: UUID,
) -> AgentSharingGrantList | Error | None:
    """List agent sharing approvals

     Human agent managers with current access to this buyer conversation can inspect exact sharing
    grants. A notification recipient is not automatically authorized.

    Args:
        agent_id (UUID):
        session_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentSharingGrantList | Error
    """

    return sync_detailed(
        agent_id=agent_id,
        client=client,
        session_id=session_id,
    ).parsed


async def asyncio_detailed(
    agent_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    session_id: UUID,
) -> Response[AgentSharingGrantList | Error]:
    """List agent sharing approvals

     Human agent managers with current access to this buyer conversation can inspect exact sharing
    grants. A notification recipient is not automatically authorized.

    Args:
        agent_id (UUID):
        session_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentSharingGrantList | Error]
    """

    kwargs = _get_kwargs(
        agent_id=agent_id,
        session_id=session_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    agent_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    session_id: UUID,
) -> AgentSharingGrantList | Error | None:
    """List agent sharing approvals

     Human agent managers with current access to this buyer conversation can inspect exact sharing
    grants. A notification recipient is not automatically authorized.

    Args:
        agent_id (UUID):
        session_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentSharingGrantList | Error
    """

    return (
        await asyncio_detailed(
            agent_id=agent_id,
            client=client,
            session_id=session_id,
        )
    ).parsed
