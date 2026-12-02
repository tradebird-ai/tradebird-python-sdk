from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.conversation import Conversation
from ...models.error import Error
from ...models.update_conversation_request import UpdateConversationRequest
from ...types import Response


def _get_kwargs(
    id: UUID,
    *,
    body: UpdateConversationRequest,
    idempotency_key: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v1/workspace/assistant-conversations/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Conversation | Error:
    if response.status_code == 200:
        response_200 = Conversation.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Conversation | Error]:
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
    body: UpdateConversationRequest,
    idempotency_key: str,
) -> Response[Conversation | Error]:
    """Update assistant conversation

     Requires conversations:write. Personal ownership and current workspace/resource permissions apply.
    Company service keys cannot impersonate a person. Private advisor chats are separate from shared
    Trade Session messages.

    Args:
        id (UUID):
        idempotency_key (str):
        body (UpdateConversationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Conversation | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateConversationRequest,
    idempotency_key: str,
) -> Conversation | Error | None:
    """Update assistant conversation

     Requires conversations:write. Personal ownership and current workspace/resource permissions apply.
    Company service keys cannot impersonate a person. Private advisor chats are separate from shared
    Trade Session messages.

    Args:
        id (UUID):
        idempotency_key (str):
        body (UpdateConversationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Conversation | Error
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateConversationRequest,
    idempotency_key: str,
) -> Response[Conversation | Error]:
    """Update assistant conversation

     Requires conversations:write. Personal ownership and current workspace/resource permissions apply.
    Company service keys cannot impersonate a person. Private advisor chats are separate from shared
    Trade Session messages.

    Args:
        id (UUID):
        idempotency_key (str):
        body (UpdateConversationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Conversation | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateConversationRequest,
    idempotency_key: str,
) -> Conversation | Error | None:
    """Update assistant conversation

     Requires conversations:write. Personal ownership and current workspace/resource permissions apply.
    Company service keys cannot impersonate a person. Private advisor chats are separate from shared
    Trade Session messages.

    Args:
        id (UUID):
        idempotency_key (str):
        body (UpdateConversationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Conversation | Error
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
