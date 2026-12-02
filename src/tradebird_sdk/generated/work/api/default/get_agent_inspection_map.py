from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.agent_inspection_map import AgentInspectionMap
from ...models.error import Error
from ...models.get_agent_inspection_map_relation_kind import GetAgentInspectionMapRelationKind
from ...types import UNSET, Response, Unset


def _get_kwargs(
    agent_id: UUID,
    *,
    revision_id: UUID | Unset = UNSET,
    cursor: str | Unset = UNSET,
    relation_kind: GetAgentInspectionMapRelationKind | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_revision_id: str | Unset = UNSET
    if not isinstance(revision_id, Unset):
        json_revision_id = str(revision_id)
    params["revision_id"] = json_revision_id

    params["cursor"] = cursor

    json_relation_kind: str | Unset = UNSET
    if not isinstance(relation_kind, Unset):
        json_relation_kind = relation_kind.value

    params["relation_kind"] = json_relation_kind

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspace/agents/{agent_id}/map".format(
            agent_id=quote(str(agent_id), safe=""),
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
    agent_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    revision_id: UUID | Unset = UNSET,
    cursor: str | Unset = UNSET,
    relation_kind: GetAgentInspectionMapRelationKind | Unset = UNSET,
) -> Response[AgentInspectionMap | Error]:
    """Get related resources for an agent

    Args:
        agent_id (UUID):
        revision_id (UUID | Unset):
        cursor (str | Unset):
        relation_kind (GetAgentInspectionMapRelationKind | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentInspectionMap | Error]
    """

    kwargs = _get_kwargs(
        agent_id=agent_id,
        revision_id=revision_id,
        cursor=cursor,
        relation_kind=relation_kind,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    agent_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    revision_id: UUID | Unset = UNSET,
    cursor: str | Unset = UNSET,
    relation_kind: GetAgentInspectionMapRelationKind | Unset = UNSET,
) -> AgentInspectionMap | Error | None:
    """Get related resources for an agent

    Args:
        agent_id (UUID):
        revision_id (UUID | Unset):
        cursor (str | Unset):
        relation_kind (GetAgentInspectionMapRelationKind | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentInspectionMap | Error
    """

    return sync_detailed(
        agent_id=agent_id,
        client=client,
        revision_id=revision_id,
        cursor=cursor,
        relation_kind=relation_kind,
    ).parsed


async def asyncio_detailed(
    agent_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    revision_id: UUID | Unset = UNSET,
    cursor: str | Unset = UNSET,
    relation_kind: GetAgentInspectionMapRelationKind | Unset = UNSET,
) -> Response[AgentInspectionMap | Error]:
    """Get related resources for an agent

    Args:
        agent_id (UUID):
        revision_id (UUID | Unset):
        cursor (str | Unset):
        relation_kind (GetAgentInspectionMapRelationKind | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentInspectionMap | Error]
    """

    kwargs = _get_kwargs(
        agent_id=agent_id,
        revision_id=revision_id,
        cursor=cursor,
        relation_kind=relation_kind,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    agent_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    revision_id: UUID | Unset = UNSET,
    cursor: str | Unset = UNSET,
    relation_kind: GetAgentInspectionMapRelationKind | Unset = UNSET,
) -> AgentInspectionMap | Error | None:
    """Get related resources for an agent

    Args:
        agent_id (UUID):
        revision_id (UUID | Unset):
        cursor (str | Unset):
        relation_kind (GetAgentInspectionMapRelationKind | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentInspectionMap | Error
    """

    return (
        await asyncio_detailed(
            agent_id=agent_id,
            client=client,
            revision_id=revision_id,
            cursor=cursor,
            relation_kind=relation_kind,
        )
    ).parsed
