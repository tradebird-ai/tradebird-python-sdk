from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.agent_revision_list import AgentRevisionList
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    agent_id: UUID,
    *,
    before_number: int | Unset = UNSET,
    x_tenant_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Tenant-Id"] = x_tenant_id

    params: dict[str, Any] = {}

    params["before_number"] = before_number

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspace/agents/{agent_id}/revisions".format(
            agent_id=quote(str(agent_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AgentRevisionList | Error:
    if response.status_code == 200:
        response_200 = AgentRevisionList.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AgentRevisionList | Error]:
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
    before_number: int | Unset = UNSET,
    x_tenant_id: str,
) -> Response[AgentRevisionList | Error]:
    """List agent revisions

    Args:
        agent_id (UUID):
        before_number (int | Unset):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentRevisionList | Error]
    """

    kwargs = _get_kwargs(
        agent_id=agent_id,
        before_number=before_number,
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
    before_number: int | Unset = UNSET,
    x_tenant_id: str,
) -> AgentRevisionList | Error | None:
    """List agent revisions

    Args:
        agent_id (UUID):
        before_number (int | Unset):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentRevisionList | Error
    """

    return sync_detailed(
        agent_id=agent_id,
        client=client,
        before_number=before_number,
        x_tenant_id=x_tenant_id,
    ).parsed


async def asyncio_detailed(
    agent_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    before_number: int | Unset = UNSET,
    x_tenant_id: str,
) -> Response[AgentRevisionList | Error]:
    """List agent revisions

    Args:
        agent_id (UUID):
        before_number (int | Unset):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentRevisionList | Error]
    """

    kwargs = _get_kwargs(
        agent_id=agent_id,
        before_number=before_number,
        x_tenant_id=x_tenant_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    agent_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    before_number: int | Unset = UNSET,
    x_tenant_id: str,
) -> AgentRevisionList | Error | None:
    """List agent revisions

    Args:
        agent_id (UUID):
        before_number (int | Unset):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentRevisionList | Error
    """

    return (
        await asyncio_detailed(
            agent_id=agent_id,
            client=client,
            before_number=before_number,
            x_tenant_id=x_tenant_id,
        )
    ).parsed
