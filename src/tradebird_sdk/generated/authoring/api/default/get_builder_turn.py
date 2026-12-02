from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.coding_request import CodingRequest
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    project_id: UUID,
    builder_conversation_id: UUID,
    builder_turn_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspace/agent-projects/{project_id}/builder-conversations/{builder_conversation_id}/turns/{builder_turn_id}".format(
            project_id=quote(str(project_id), safe=""),
            builder_conversation_id=quote(str(builder_conversation_id), safe=""),
            builder_turn_id=quote(str(builder_turn_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CodingRequest | Error:
    if response.status_code == 200:
        response_200 = CodingRequest.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[CodingRequest | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    project_id: UUID,
    builder_conversation_id: UUID,
    builder_turn_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[CodingRequest | Error]:
    """Get a builder turn

     Use the turn `id` from [Start a builder turn](#tag/builder-conversations/POST/workspace/agent-
    projects/{project_id}/builder-conversations/{builder_conversation_id}/turns) or [List builder
    turns](#tag/builder-conversations/GET/workspace/agent-projects/{project_id}/builder-
    conversations/{builder_conversation_id}/turns). Read `state` and `reason` to see whether the turn is
    running, needs attention, or has ended. If the builder asks a question, read its events for the
    question and use [Answer a builder question](#tag/builder-conversations/POST/workspace/agent-
    projects/{project_id}/builder-
    conversations/{builder_conversation_id}/turns/{builder_turn_id}/answers).

    Args:
        project_id (UUID):
        builder_conversation_id (UUID):
        builder_turn_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CodingRequest | Error]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        builder_conversation_id=builder_conversation_id,
        builder_turn_id=builder_turn_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    project_id: UUID,
    builder_conversation_id: UUID,
    builder_turn_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> CodingRequest | Error | None:
    """Get a builder turn

     Use the turn `id` from [Start a builder turn](#tag/builder-conversations/POST/workspace/agent-
    projects/{project_id}/builder-conversations/{builder_conversation_id}/turns) or [List builder
    turns](#tag/builder-conversations/GET/workspace/agent-projects/{project_id}/builder-
    conversations/{builder_conversation_id}/turns). Read `state` and `reason` to see whether the turn is
    running, needs attention, or has ended. If the builder asks a question, read its events for the
    question and use [Answer a builder question](#tag/builder-conversations/POST/workspace/agent-
    projects/{project_id}/builder-
    conversations/{builder_conversation_id}/turns/{builder_turn_id}/answers).

    Args:
        project_id (UUID):
        builder_conversation_id (UUID):
        builder_turn_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CodingRequest | Error
    """

    return sync_detailed(
        project_id=project_id,
        builder_conversation_id=builder_conversation_id,
        builder_turn_id=builder_turn_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    project_id: UUID,
    builder_conversation_id: UUID,
    builder_turn_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[CodingRequest | Error]:
    """Get a builder turn

     Use the turn `id` from [Start a builder turn](#tag/builder-conversations/POST/workspace/agent-
    projects/{project_id}/builder-conversations/{builder_conversation_id}/turns) or [List builder
    turns](#tag/builder-conversations/GET/workspace/agent-projects/{project_id}/builder-
    conversations/{builder_conversation_id}/turns). Read `state` and `reason` to see whether the turn is
    running, needs attention, or has ended. If the builder asks a question, read its events for the
    question and use [Answer a builder question](#tag/builder-conversations/POST/workspace/agent-
    projects/{project_id}/builder-
    conversations/{builder_conversation_id}/turns/{builder_turn_id}/answers).

    Args:
        project_id (UUID):
        builder_conversation_id (UUID):
        builder_turn_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CodingRequest | Error]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        builder_conversation_id=builder_conversation_id,
        builder_turn_id=builder_turn_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_id: UUID,
    builder_conversation_id: UUID,
    builder_turn_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> CodingRequest | Error | None:
    """Get a builder turn

     Use the turn `id` from [Start a builder turn](#tag/builder-conversations/POST/workspace/agent-
    projects/{project_id}/builder-conversations/{builder_conversation_id}/turns) or [List builder
    turns](#tag/builder-conversations/GET/workspace/agent-projects/{project_id}/builder-
    conversations/{builder_conversation_id}/turns). Read `state` and `reason` to see whether the turn is
    running, needs attention, or has ended. If the builder asks a question, read its events for the
    question and use [Answer a builder question](#tag/builder-conversations/POST/workspace/agent-
    projects/{project_id}/builder-
    conversations/{builder_conversation_id}/turns/{builder_turn_id}/answers).

    Args:
        project_id (UUID):
        builder_conversation_id (UUID):
        builder_turn_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CodingRequest | Error
    """

    return (
        await asyncio_detailed(
            project_id=project_id,
            builder_conversation_id=builder_conversation_id,
            builder_turn_id=builder_turn_id,
            client=client,
        )
    ).parsed
