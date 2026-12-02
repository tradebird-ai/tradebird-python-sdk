from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.work_activity_page import WorkActivityPage
from ...types import UNSET, Response, Unset


def _get_kwargs(
    agent_run_id: UUID,
    *,
    cursor: str | Unset = UNSET,
    after_sequence: int | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["cursor"] = cursor

    params["after_sequence"] = after_sequence

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspace/agent-runs/{agent_run_id}/activity".format(
            agent_run_id=quote(str(agent_run_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | WorkActivityPage:
    if response.status_code == 200:
        response_200 = WorkActivityPage.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | WorkActivityPage]:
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
    after_sequence: int | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Response[Error | WorkActivityPage]:
    """List agent run activity

    Args:
        agent_run_id (UUID):
        cursor (str | Unset):
        after_sequence (int | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WorkActivityPage]
    """

    kwargs = _get_kwargs(
        agent_run_id=agent_run_id,
        cursor=cursor,
        after_sequence=after_sequence,
        limit=limit,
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
    after_sequence: int | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Error | WorkActivityPage | None:
    """List agent run activity

    Args:
        agent_run_id (UUID):
        cursor (str | Unset):
        after_sequence (int | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WorkActivityPage
    """

    return sync_detailed(
        agent_run_id=agent_run_id,
        client=client,
        cursor=cursor,
        after_sequence=after_sequence,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    agent_run_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    cursor: str | Unset = UNSET,
    after_sequence: int | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Response[Error | WorkActivityPage]:
    """List agent run activity

    Args:
        agent_run_id (UUID):
        cursor (str | Unset):
        after_sequence (int | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WorkActivityPage]
    """

    kwargs = _get_kwargs(
        agent_run_id=agent_run_id,
        cursor=cursor,
        after_sequence=after_sequence,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    agent_run_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    cursor: str | Unset = UNSET,
    after_sequence: int | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Error | WorkActivityPage | None:
    """List agent run activity

    Args:
        agent_run_id (UUID):
        cursor (str | Unset):
        after_sequence (int | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WorkActivityPage
    """

    return (
        await asyncio_detailed(
            agent_run_id=agent_run_id,
            client=client,
            cursor=cursor,
            after_sequence=after_sequence,
            limit=limit,
        )
    ).parsed
