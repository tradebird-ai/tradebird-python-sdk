from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.work_list import WorkList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    conversation_id: UUID | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_conversation_id: str | Unset = UNSET
    if not isinstance(conversation_id, Unset):
        json_conversation_id = str(conversation_id)
    params["conversation_id"] = json_conversation_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspace/agent-runs",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | WorkList:
    if response.status_code == 200:
        response_200 = WorkList.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | WorkList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    conversation_id: UUID | Unset = UNSET,
) -> Response[Error | WorkList]:
    """List agent runs

     List runs you can read. Use the response `id` to [get a run](#tag/agent-runs/GET/workspace/agent-
    runs/{agent_run_id}). To receive snapshots for an assistant conversation, set `conversation_id` and
    send `Accept: text/event-stream`. Each stream starts with the current snapshot. If you receive
    `access_changed`, clear cached content for the stream. Use `application/json` for a regular list.

    Args:
        conversation_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WorkList]
    """

    kwargs = _get_kwargs(
        conversation_id=conversation_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    conversation_id: UUID | Unset = UNSET,
) -> Error | WorkList | None:
    """List agent runs

     List runs you can read. Use the response `id` to [get a run](#tag/agent-runs/GET/workspace/agent-
    runs/{agent_run_id}). To receive snapshots for an assistant conversation, set `conversation_id` and
    send `Accept: text/event-stream`. Each stream starts with the current snapshot. If you receive
    `access_changed`, clear cached content for the stream. Use `application/json` for a regular list.

    Args:
        conversation_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WorkList
    """

    return sync_detailed(
        client=client,
        conversation_id=conversation_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    conversation_id: UUID | Unset = UNSET,
) -> Response[Error | WorkList]:
    """List agent runs

     List runs you can read. Use the response `id` to [get a run](#tag/agent-runs/GET/workspace/agent-
    runs/{agent_run_id}). To receive snapshots for an assistant conversation, set `conversation_id` and
    send `Accept: text/event-stream`. Each stream starts with the current snapshot. If you receive
    `access_changed`, clear cached content for the stream. Use `application/json` for a regular list.

    Args:
        conversation_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WorkList]
    """

    kwargs = _get_kwargs(
        conversation_id=conversation_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    conversation_id: UUID | Unset = UNSET,
) -> Error | WorkList | None:
    """List agent runs

     List runs you can read. Use the response `id` to [get a run](#tag/agent-runs/GET/workspace/agent-
    runs/{agent_run_id}). To receive snapshots for an assistant conversation, set `conversation_id` and
    send `Accept: text/event-stream`. Each stream starts with the current snapshot. If you receive
    `access_changed`, clear cached content for the stream. Use `application/json` for a regular list.

    Args:
        conversation_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WorkList
    """

    return (
        await asyncio_detailed(
            client=client,
            conversation_id=conversation_id,
        )
    ).parsed
