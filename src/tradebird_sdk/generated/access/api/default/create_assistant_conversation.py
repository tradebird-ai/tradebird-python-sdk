from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.conversation import Conversation
from ...models.create_conversation_request import CreateConversationRequest
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    *,
    body: CreateConversationRequest,
    idempotency_key: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/assistant-conversations",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Conversation | Error:
    if response.status_code == 201:
        response_201 = Conversation.from_dict(response.json())

        return response_201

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
    *,
    client: AuthenticatedClient | Client,
    body: CreateConversationRequest,
    idempotency_key: str,
) -> Response[Conversation | Error]:
    """Create assistant conversation

     Requires conversations:write. Personal ownership and current workspace/resource permissions apply.
    Company service keys cannot impersonate a person. Private advisor chats are separate from shared
    Trade Session messages.

    Args:
        idempotency_key (str):
        body (CreateConversationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Conversation | Error]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: CreateConversationRequest,
    idempotency_key: str,
) -> Conversation | Error | None:
    """Create assistant conversation

     Requires conversations:write. Personal ownership and current workspace/resource permissions apply.
    Company service keys cannot impersonate a person. Private advisor chats are separate from shared
    Trade Session messages.

    Args:
        idempotency_key (str):
        body (CreateConversationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Conversation | Error
    """

    return sync_detailed(
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateConversationRequest,
    idempotency_key: str,
) -> Response[Conversation | Error]:
    """Create assistant conversation

     Requires conversations:write. Personal ownership and current workspace/resource permissions apply.
    Company service keys cannot impersonate a person. Private advisor chats are separate from shared
    Trade Session messages.

    Args:
        idempotency_key (str):
        body (CreateConversationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Conversation | Error]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: CreateConversationRequest,
    idempotency_key: str,
) -> Conversation | Error | None:
    """Create assistant conversation

     Requires conversations:write. Personal ownership and current workspace/resource permissions apply.
    Company service keys cannot impersonate a person. Private advisor chats are separate from shared
    Trade Session messages.

    Args:
        idempotency_key (str):
        body (CreateConversationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Conversation | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
