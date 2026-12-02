from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.network_conversation import NetworkConversation
from ...models.network_conversation_lookup import NetworkConversationLookup
from ...models.network_error import NetworkError
from ...types import Response


def _get_kwargs(
    *,
    body: NetworkConversationLookup,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/network/anonymous/conversations/read",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> NetworkConversation | NetworkError:
    if response.status_code == 200:
        response_200 = NetworkConversation.from_dict(response.json())

        return response_200

    response_default = NetworkError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[NetworkConversation | NetworkError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: NetworkConversationLookup,
) -> Response[NetworkConversation | NetworkError]:
    """Get an anonymous buyer conversation

     Read a conversation using the company-bound context token from [Open an anonymous buyer
    context](#tag/buyer-conversations/POST/network/anonymous/context). Send the token in the request
    body. The response contains only the buyer-facing conversation.

    Args:
        body (NetworkConversationLookup):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[NetworkConversation | NetworkError]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: NetworkConversationLookup,
) -> NetworkConversation | NetworkError | None:
    """Get an anonymous buyer conversation

     Read a conversation using the company-bound context token from [Open an anonymous buyer
    context](#tag/buyer-conversations/POST/network/anonymous/context). Send the token in the request
    body. The response contains only the buyer-facing conversation.

    Args:
        body (NetworkConversationLookup):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        NetworkConversation | NetworkError
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: NetworkConversationLookup,
) -> Response[NetworkConversation | NetworkError]:
    """Get an anonymous buyer conversation

     Read a conversation using the company-bound context token from [Open an anonymous buyer
    context](#tag/buyer-conversations/POST/network/anonymous/context). Send the token in the request
    body. The response contains only the buyer-facing conversation.

    Args:
        body (NetworkConversationLookup):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[NetworkConversation | NetworkError]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: NetworkConversationLookup,
) -> NetworkConversation | NetworkError | None:
    """Get an anonymous buyer conversation

     Read a conversation using the company-bound context token from [Open an anonymous buyer
    context](#tag/buyer-conversations/POST/network/anonymous/context). Send the token in the request
    body. The response contains only the buyer-facing conversation.

    Args:
        body (NetworkConversationLookup):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        NetworkConversation | NetworkError
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
