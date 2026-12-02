from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.agent_inspection_map import AgentInspectionMap
from ...models.error import Error
from ...models.get_work_map_relation_kind import GetWorkMapRelationKind
from ...types import UNSET, Response, Unset


def _get_kwargs(
    agent_run_id: UUID,
    *,
    cursor: str | Unset = UNSET,
    relation_kind: GetWorkMapRelationKind | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["cursor"] = cursor

    json_relation_kind: str | Unset = UNSET
    if not isinstance(relation_kind, Unset):
        json_relation_kind = relation_kind.value

    params["relation_kind"] = json_relation_kind

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspace/agent-runs/{agent_run_id}/map".format(
            agent_run_id=quote(str(agent_run_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AgentInspectionMap | Error:
    if response.status_code == 200:
        response_200 = AgentInspectionMap.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AgentInspectionMap | Error]:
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
    cursor: str | Unset = UNSET,
    relation_kind: GetWorkMapRelationKind | Unset = UNSET,
) -> Response[AgentInspectionMap | Error]:
    """List related resources for an agent run

    Args:
        agent_run_id (UUID):
        cursor (str | Unset):
        relation_kind (GetWorkMapRelationKind | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentInspectionMap | Error]
    """

    kwargs = _get_kwargs(
        agent_run_id=agent_run_id,
        cursor=cursor,
        relation_kind=relation_kind,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    agent_run_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    cursor: str | Unset = UNSET,
    relation_kind: GetWorkMapRelationKind | Unset = UNSET,
) -> AgentInspectionMap | Error | None:
    """List related resources for an agent run

    Args:
        agent_run_id (UUID):
        cursor (str | Unset):
        relation_kind (GetWorkMapRelationKind | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentInspectionMap | Error
    """

    return sync_detailed(
        agent_run_id=agent_run_id,
        client=client,
        cursor=cursor,
        relation_kind=relation_kind,
    ).parsed


async def asyncio_detailed(
    agent_run_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    cursor: str | Unset = UNSET,
    relation_kind: GetWorkMapRelationKind | Unset = UNSET,
) -> Response[AgentInspectionMap | Error]:
    """List related resources for an agent run

    Args:
        agent_run_id (UUID):
        cursor (str | Unset):
        relation_kind (GetWorkMapRelationKind | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentInspectionMap | Error]
    """

    kwargs = _get_kwargs(
        agent_run_id=agent_run_id,
        cursor=cursor,
        relation_kind=relation_kind,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    agent_run_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    cursor: str | Unset = UNSET,
    relation_kind: GetWorkMapRelationKind | Unset = UNSET,
) -> AgentInspectionMap | Error | None:
    """List related resources for an agent run

    Args:
        agent_run_id (UUID):
        cursor (str | Unset):
        relation_kind (GetWorkMapRelationKind | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentInspectionMap | Error
    """

    return (
        await asyncio_detailed(
            agent_run_id=agent_run_id,
            client=client,
            cursor=cursor,
            relation_kind=relation_kind,
        )
    ).parsed
