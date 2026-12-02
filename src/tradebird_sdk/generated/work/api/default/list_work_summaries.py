from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_work_summaries_direction import ListWorkSummariesDirection
from ...models.list_work_summaries_purpose import ListWorkSummariesPurpose
from ...models.list_work_summaries_sort import ListWorkSummariesSort
from ...models.work_status import WorkStatus
from ...models.work_summary_page import WorkSummaryPage
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    search: str | Unset = UNSET,
    sort: ListWorkSummariesSort | Unset = ListWorkSummariesSort.CREATED_AT,
    direction: ListWorkSummariesDirection | Unset = ListWorkSummariesDirection.DESC,
    agent_id: UUID | Unset = UNSET,
    conversation_id: UUID | Unset = UNSET,
    parent_id: UUID | Unset = UNSET,
    status: WorkStatus | Unset = UNSET,
    purpose: ListWorkSummariesPurpose | Unset = UNSET,
    roots_only: bool | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["search"] = search

    json_sort: str | Unset = UNSET
    if not isinstance(sort, Unset):
        json_sort = sort.value

    params["sort"] = json_sort

    json_direction: str | Unset = UNSET
    if not isinstance(direction, Unset):
        json_direction = direction.value

    params["direction"] = json_direction

    json_agent_id: str | Unset = UNSET
    if not isinstance(agent_id, Unset):
        json_agent_id = str(agent_id)
    params["agent_id"] = json_agent_id

    json_conversation_id: str | Unset = UNSET
    if not isinstance(conversation_id, Unset):
        json_conversation_id = str(conversation_id)
    params["conversation_id"] = json_conversation_id

    json_parent_id: str | Unset = UNSET
    if not isinstance(parent_id, Unset):
        json_parent_id = str(parent_id)
    params["parent_id"] = json_parent_id

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status.value

    params["status"] = json_status

    json_purpose: str | Unset = UNSET
    if not isinstance(purpose, Unset):
        json_purpose = purpose.value

    params["purpose"] = json_purpose

    params["roots_only"] = roots_only

    params["cursor"] = cursor

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspace/agent-runs/summaries",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | WorkSummaryPage:
    if response.status_code == 200:
        response_200 = WorkSummaryPage.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | WorkSummaryPage]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    search: str | Unset = UNSET,
    sort: ListWorkSummariesSort | Unset = ListWorkSummariesSort.CREATED_AT,
    direction: ListWorkSummariesDirection | Unset = ListWorkSummariesDirection.DESC,
    agent_id: UUID | Unset = UNSET,
    conversation_id: UUID | Unset = UNSET,
    parent_id: UUID | Unset = UNSET,
    status: WorkStatus | Unset = UNSET,
    purpose: ListWorkSummariesPurpose | Unset = UNSET,
    roots_only: bool | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Response[Error | WorkSummaryPage]:
    """List agent run summaries

     Read the runs you can inspect without loading each run's full state. Use a run ID with [Get an agent
    run](#tag/agent-runs/GET/workspace/agent-runs/{agent_run_id}) or [Inspect an agent run](#tag/agent-
    runs/GET/workspace/agent-runs/{agent_run_id}/inspection).

    Args:
        search (str | Unset):
        sort (ListWorkSummariesSort | Unset):  Default: ListWorkSummariesSort.CREATED_AT.
        direction (ListWorkSummariesDirection | Unset):  Default: ListWorkSummariesDirection.DESC.
        agent_id (UUID | Unset):
        conversation_id (UUID | Unset):
        parent_id (UUID | Unset):
        status (WorkStatus | Unset):
        purpose (ListWorkSummariesPurpose | Unset):
        roots_only (bool | Unset):
        cursor (str | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WorkSummaryPage]
    """

    kwargs = _get_kwargs(
        search=search,
        sort=sort,
        direction=direction,
        agent_id=agent_id,
        conversation_id=conversation_id,
        parent_id=parent_id,
        status=status,
        purpose=purpose,
        roots_only=roots_only,
        cursor=cursor,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    search: str | Unset = UNSET,
    sort: ListWorkSummariesSort | Unset = ListWorkSummariesSort.CREATED_AT,
    direction: ListWorkSummariesDirection | Unset = ListWorkSummariesDirection.DESC,
    agent_id: UUID | Unset = UNSET,
    conversation_id: UUID | Unset = UNSET,
    parent_id: UUID | Unset = UNSET,
    status: WorkStatus | Unset = UNSET,
    purpose: ListWorkSummariesPurpose | Unset = UNSET,
    roots_only: bool | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Error | WorkSummaryPage | None:
    """List agent run summaries

     Read the runs you can inspect without loading each run's full state. Use a run ID with [Get an agent
    run](#tag/agent-runs/GET/workspace/agent-runs/{agent_run_id}) or [Inspect an agent run](#tag/agent-
    runs/GET/workspace/agent-runs/{agent_run_id}/inspection).

    Args:
        search (str | Unset):
        sort (ListWorkSummariesSort | Unset):  Default: ListWorkSummariesSort.CREATED_AT.
        direction (ListWorkSummariesDirection | Unset):  Default: ListWorkSummariesDirection.DESC.
        agent_id (UUID | Unset):
        conversation_id (UUID | Unset):
        parent_id (UUID | Unset):
        status (WorkStatus | Unset):
        purpose (ListWorkSummariesPurpose | Unset):
        roots_only (bool | Unset):
        cursor (str | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WorkSummaryPage
    """

    return sync_detailed(
        client=client,
        search=search,
        sort=sort,
        direction=direction,
        agent_id=agent_id,
        conversation_id=conversation_id,
        parent_id=parent_id,
        status=status,
        purpose=purpose,
        roots_only=roots_only,
        cursor=cursor,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    search: str | Unset = UNSET,
    sort: ListWorkSummariesSort | Unset = ListWorkSummariesSort.CREATED_AT,
    direction: ListWorkSummariesDirection | Unset = ListWorkSummariesDirection.DESC,
    agent_id: UUID | Unset = UNSET,
    conversation_id: UUID | Unset = UNSET,
    parent_id: UUID | Unset = UNSET,
    status: WorkStatus | Unset = UNSET,
    purpose: ListWorkSummariesPurpose | Unset = UNSET,
    roots_only: bool | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Response[Error | WorkSummaryPage]:
    """List agent run summaries

     Read the runs you can inspect without loading each run's full state. Use a run ID with [Get an agent
    run](#tag/agent-runs/GET/workspace/agent-runs/{agent_run_id}) or [Inspect an agent run](#tag/agent-
    runs/GET/workspace/agent-runs/{agent_run_id}/inspection).

    Args:
        search (str | Unset):
        sort (ListWorkSummariesSort | Unset):  Default: ListWorkSummariesSort.CREATED_AT.
        direction (ListWorkSummariesDirection | Unset):  Default: ListWorkSummariesDirection.DESC.
        agent_id (UUID | Unset):
        conversation_id (UUID | Unset):
        parent_id (UUID | Unset):
        status (WorkStatus | Unset):
        purpose (ListWorkSummariesPurpose | Unset):
        roots_only (bool | Unset):
        cursor (str | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WorkSummaryPage]
    """

    kwargs = _get_kwargs(
        search=search,
        sort=sort,
        direction=direction,
        agent_id=agent_id,
        conversation_id=conversation_id,
        parent_id=parent_id,
        status=status,
        purpose=purpose,
        roots_only=roots_only,
        cursor=cursor,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    search: str | Unset = UNSET,
    sort: ListWorkSummariesSort | Unset = ListWorkSummariesSort.CREATED_AT,
    direction: ListWorkSummariesDirection | Unset = ListWorkSummariesDirection.DESC,
    agent_id: UUID | Unset = UNSET,
    conversation_id: UUID | Unset = UNSET,
    parent_id: UUID | Unset = UNSET,
    status: WorkStatus | Unset = UNSET,
    purpose: ListWorkSummariesPurpose | Unset = UNSET,
    roots_only: bool | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Error | WorkSummaryPage | None:
    """List agent run summaries

     Read the runs you can inspect without loading each run's full state. Use a run ID with [Get an agent
    run](#tag/agent-runs/GET/workspace/agent-runs/{agent_run_id}) or [Inspect an agent run](#tag/agent-
    runs/GET/workspace/agent-runs/{agent_run_id}/inspection).

    Args:
        search (str | Unset):
        sort (ListWorkSummariesSort | Unset):  Default: ListWorkSummariesSort.CREATED_AT.
        direction (ListWorkSummariesDirection | Unset):  Default: ListWorkSummariesDirection.DESC.
        agent_id (UUID | Unset):
        conversation_id (UUID | Unset):
        parent_id (UUID | Unset):
        status (WorkStatus | Unset):
        purpose (ListWorkSummariesPurpose | Unset):
        roots_only (bool | Unset):
        cursor (str | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WorkSummaryPage
    """

    return (
        await asyncio_detailed(
            client=client,
            search=search,
            sort=sort,
            direction=direction,
            agent_id=agent_id,
            conversation_id=conversation_id,
            parent_id=parent_id,
            status=status,
            purpose=purpose,
            roots_only=roots_only,
            cursor=cursor,
            limit=limit,
        )
    ).parsed
