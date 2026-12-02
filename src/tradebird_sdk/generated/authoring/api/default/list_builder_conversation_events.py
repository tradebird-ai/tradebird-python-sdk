from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.coding_event_list import CodingEventList
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    project_id: UUID,
    builder_conversation_id: UUID,
    *,
    after: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["after"] = after

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspace/agent-projects/{project_id}/builder-conversations/{builder_conversation_id}/events".format(
            project_id=quote(str(project_id), safe=""),
            builder_conversation_id=quote(str(builder_conversation_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CodingEventList | Error:
    if response.status_code == 200:
        response_200 = CodingEventList.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[CodingEventList | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    project_id: UUID,
    builder_conversation_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    after: int | Unset = UNSET,
) -> Response[CodingEventList | Error]:
    """List builder conversation events

     Read recorded activity for a builder conversation. Use [Get a builder turn](#tag/builder-
    conversations/GET/workspace/agent-projects/{project_id}/builder-
    conversations/{builder_conversation_id}/turns/{builder_turn_id}) to read the current state of a
    particular turn.

    Args:
        project_id (UUID):
        builder_conversation_id (UUID):
        after (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CodingEventList | Error]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        builder_conversation_id=builder_conversation_id,
        after=after,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    project_id: UUID,
    builder_conversation_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    after: int | Unset = UNSET,
) -> CodingEventList | Error | None:
    """List builder conversation events

     Read recorded activity for a builder conversation. Use [Get a builder turn](#tag/builder-
    conversations/GET/workspace/agent-projects/{project_id}/builder-
    conversations/{builder_conversation_id}/turns/{builder_turn_id}) to read the current state of a
    particular turn.

    Args:
        project_id (UUID):
        builder_conversation_id (UUID):
        after (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CodingEventList | Error
    """

    return sync_detailed(
        project_id=project_id,
        builder_conversation_id=builder_conversation_id,
        client=client,
        after=after,
    ).parsed


async def asyncio_detailed(
    project_id: UUID,
    builder_conversation_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    after: int | Unset = UNSET,
) -> Response[CodingEventList | Error]:
    """List builder conversation events

     Read recorded activity for a builder conversation. Use [Get a builder turn](#tag/builder-
    conversations/GET/workspace/agent-projects/{project_id}/builder-
    conversations/{builder_conversation_id}/turns/{builder_turn_id}) to read the current state of a
    particular turn.

    Args:
        project_id (UUID):
        builder_conversation_id (UUID):
        after (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CodingEventList | Error]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        builder_conversation_id=builder_conversation_id,
        after=after,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_id: UUID,
    builder_conversation_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    after: int | Unset = UNSET,
) -> CodingEventList | Error | None:
    """List builder conversation events

     Read recorded activity for a builder conversation. Use [Get a builder turn](#tag/builder-
    conversations/GET/workspace/agent-projects/{project_id}/builder-
    conversations/{builder_conversation_id}/turns/{builder_turn_id}) to read the current state of a
    particular turn.

    Args:
        project_id (UUID):
        builder_conversation_id (UUID):
        after (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CodingEventList | Error
    """

    return (
        await asyncio_detailed(
            project_id=project_id,
            builder_conversation_id=builder_conversation_id,
            client=client,
            after=after,
        )
    ).parsed
