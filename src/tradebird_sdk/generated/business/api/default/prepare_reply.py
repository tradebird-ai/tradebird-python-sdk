from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.prepare_reply import PrepareReply
from ...models.reply_proposal import ReplyProposal
from ...types import Response


def _get_kwargs(
    *,
    body: PrepareReply,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/replies",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | ReplyProposal:
    if response.status_code == 200:
        response_200 = ReplyProposal.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | ReplyProposal]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: PrepareReply,
) -> Response[Error | ReplyProposal]:
    """Prepare a reply for approval

     Create a proposal that pins the message text, conversation, and attachment versions. Show it to the
    eligible reviewer, then use [Approve or decline a proposed reply](#tag/buyer-
    conversations/POST/workspace/replies/{id}/decision) with the exact proposal.

    Args:
        body (PrepareReply):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ReplyProposal]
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
    body: PrepareReply,
) -> Error | ReplyProposal | None:
    """Prepare a reply for approval

     Create a proposal that pins the message text, conversation, and attachment versions. Show it to the
    eligible reviewer, then use [Approve or decline a proposed reply](#tag/buyer-
    conversations/POST/workspace/replies/{id}/decision) with the exact proposal.

    Args:
        body (PrepareReply):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ReplyProposal
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: PrepareReply,
) -> Response[Error | ReplyProposal]:
    """Prepare a reply for approval

     Create a proposal that pins the message text, conversation, and attachment versions. Show it to the
    eligible reviewer, then use [Approve or decline a proposed reply](#tag/buyer-
    conversations/POST/workspace/replies/{id}/decision) with the exact proposal.

    Args:
        body (PrepareReply):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ReplyProposal]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: PrepareReply,
) -> Error | ReplyProposal | None:
    """Prepare a reply for approval

     Create a proposal that pins the message text, conversation, and attachment versions. Show it to the
    eligible reviewer, then use [Approve or decline a proposed reply](#tag/buyer-
    conversations/POST/workspace/replies/{id}/decision) with the exact proposal.

    Args:
        body (PrepareReply):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ReplyProposal
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
