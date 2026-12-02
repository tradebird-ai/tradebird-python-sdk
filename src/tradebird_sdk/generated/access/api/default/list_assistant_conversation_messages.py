from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.assistant_conversation_message_page import AssistantConversationMessagePage
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: UUID,
    *,
    starting_after: UUID | Unset = UNSET,
    ending_before: UUID | Unset = UNSET,
    limit: int | Unset = 50,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_starting_after: str | Unset = UNSET
    if not isinstance(starting_after, Unset):
        json_starting_after = str(starting_after)
    params["starting_after"] = json_starting_after

    json_ending_before: str | Unset = UNSET
    if not isinstance(ending_before, Unset):
        json_ending_before = str(ending_before)
    params["ending_before"] = json_ending_before

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspace/assistant-conversations/{id}/messages".format(
            id=quote(str(id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AssistantConversationMessagePage | Error:
    if response.status_code == 200:
        response_200 = AssistantConversationMessagePage.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AssistantConversationMessagePage | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    starting_after: UUID | Unset = UNSET,
    ending_before: UUID | Unset = UNSET,
    limit: int | Unset = 50,
) -> Response[AssistantConversationMessagePage | Error]:
    """List assistant conversation messages

     Requires conversations:read. Personal ownership and current workspace/resource permissions apply.
    Company service keys cannot impersonate a person. Private advisor chats are separate from shared
    Trade Session messages.

    Args:
        id (UUID):
        starting_after (UUID | Unset):
        ending_before (UUID | Unset):
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AssistantConversationMessagePage | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        starting_after=starting_after,
        ending_before=ending_before,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    starting_after: UUID | Unset = UNSET,
    ending_before: UUID | Unset = UNSET,
    limit: int | Unset = 50,
) -> AssistantConversationMessagePage | Error | None:
    """List assistant conversation messages

     Requires conversations:read. Personal ownership and current workspace/resource permissions apply.
    Company service keys cannot impersonate a person. Private advisor chats are separate from shared
    Trade Session messages.

    Args:
        id (UUID):
        starting_after (UUID | Unset):
        ending_before (UUID | Unset):
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AssistantConversationMessagePage | Error
    """

    return sync_detailed(
        id=id,
        client=client,
        starting_after=starting_after,
        ending_before=ending_before,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    starting_after: UUID | Unset = UNSET,
    ending_before: UUID | Unset = UNSET,
    limit: int | Unset = 50,
) -> Response[AssistantConversationMessagePage | Error]:
    """List assistant conversation messages

     Requires conversations:read. Personal ownership and current workspace/resource permissions apply.
    Company service keys cannot impersonate a person. Private advisor chats are separate from shared
    Trade Session messages.

    Args:
        id (UUID):
        starting_after (UUID | Unset):
        ending_before (UUID | Unset):
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AssistantConversationMessagePage | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        starting_after=starting_after,
        ending_before=ending_before,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    starting_after: UUID | Unset = UNSET,
    ending_before: UUID | Unset = UNSET,
    limit: int | Unset = 50,
) -> AssistantConversationMessagePage | Error | None:
    """List assistant conversation messages

     Requires conversations:read. Personal ownership and current workspace/resource permissions apply.
    Company service keys cannot impersonate a person. Private advisor chats are separate from shared
    Trade Session messages.

    Args:
        id (UUID):
        starting_after (UUID | Unset):
        ending_before (UUID | Unset):
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AssistantConversationMessagePage | Error
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            starting_after=starting_after,
            ending_before=ending_before,
            limit=limit,
        )
    ).parsed
