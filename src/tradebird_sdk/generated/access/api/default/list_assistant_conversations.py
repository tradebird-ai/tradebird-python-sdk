from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.assistant_conversation_page import AssistantConversationPage
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    before: UUID | Unset = UNSET,
    buying_space_id: UUID | Unset = UNSET,
    archived: bool | Unset = False,
    limit: int | Unset = 20,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_before: str | Unset = UNSET
    if not isinstance(before, Unset):
        json_before = str(before)
    params["before"] = json_before

    json_buying_space_id: str | Unset = UNSET
    if not isinstance(buying_space_id, Unset):
        json_buying_space_id = str(buying_space_id)
    params["buying_space_id"] = json_buying_space_id

    params["archived"] = archived

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspace/assistant-conversations",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AssistantConversationPage | Error:
    if response.status_code == 200:
        response_200 = AssistantConversationPage.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AssistantConversationPage | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    before: UUID | Unset = UNSET,
    buying_space_id: UUID | Unset = UNSET,
    archived: bool | Unset = False,
    limit: int | Unset = 20,
) -> Response[AssistantConversationPage | Error]:
    """List assistant conversations

     Requires conversations:read. Personal ownership and current workspace/resource permissions apply.
    Company service keys cannot impersonate a person. Private advisor chats are separate from shared
    Trade Session messages.

    Args:
        before (UUID | Unset):
        buying_space_id (UUID | Unset):
        archived (bool | Unset):  Default: False.
        limit (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AssistantConversationPage | Error]
    """

    kwargs = _get_kwargs(
        before=before,
        buying_space_id=buying_space_id,
        archived=archived,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    before: UUID | Unset = UNSET,
    buying_space_id: UUID | Unset = UNSET,
    archived: bool | Unset = False,
    limit: int | Unset = 20,
) -> AssistantConversationPage | Error | None:
    """List assistant conversations

     Requires conversations:read. Personal ownership and current workspace/resource permissions apply.
    Company service keys cannot impersonate a person. Private advisor chats are separate from shared
    Trade Session messages.

    Args:
        before (UUID | Unset):
        buying_space_id (UUID | Unset):
        archived (bool | Unset):  Default: False.
        limit (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AssistantConversationPage | Error
    """

    return sync_detailed(
        client=client,
        before=before,
        buying_space_id=buying_space_id,
        archived=archived,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    before: UUID | Unset = UNSET,
    buying_space_id: UUID | Unset = UNSET,
    archived: bool | Unset = False,
    limit: int | Unset = 20,
) -> Response[AssistantConversationPage | Error]:
    """List assistant conversations

     Requires conversations:read. Personal ownership and current workspace/resource permissions apply.
    Company service keys cannot impersonate a person. Private advisor chats are separate from shared
    Trade Session messages.

    Args:
        before (UUID | Unset):
        buying_space_id (UUID | Unset):
        archived (bool | Unset):  Default: False.
        limit (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AssistantConversationPage | Error]
    """

    kwargs = _get_kwargs(
        before=before,
        buying_space_id=buying_space_id,
        archived=archived,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    before: UUID | Unset = UNSET,
    buying_space_id: UUID | Unset = UNSET,
    archived: bool | Unset = False,
    limit: int | Unset = 20,
) -> AssistantConversationPage | Error | None:
    """List assistant conversations

     Requires conversations:read. Personal ownership and current workspace/resource permissions apply.
    Company service keys cannot impersonate a person. Private advisor chats are separate from shared
    Trade Session messages.

    Args:
        before (UUID | Unset):
        buying_space_id (UUID | Unset):
        archived (bool | Unset):  Default: False.
        limit (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AssistantConversationPage | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            before=before,
            buying_space_id=buying_space_id,
            archived=archived,
            limit=limit,
        )
    ).parsed
