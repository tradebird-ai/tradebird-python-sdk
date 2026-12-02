from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.reply_decision import ReplyDecision
from ...models.reply_proposal import ReplyProposal
from ...types import Response


def _get_kwargs(
    id: UUID,
    *,
    body: ReplyDecision,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/replies/{id}/decision".format(
            id=quote(str(id), safe=""),
        ),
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
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ReplyDecision,
) -> Response[Error | ReplyProposal]:
    """Approve or decline a proposed reply

     Record the eligible person's decision against the exact proposal and fingerprint. An approved reply
    can commit a shared message. Use the receipt to recover the message ID after an uncertain response
    and check delivery separately when the conversation uses email.

    Args:
        id (UUID):
        body (ReplyDecision):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ReplyProposal]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ReplyDecision,
) -> Error | ReplyProposal | None:
    """Approve or decline a proposed reply

     Record the eligible person's decision against the exact proposal and fingerprint. An approved reply
    can commit a shared message. Use the receipt to recover the message ID after an uncertain response
    and check delivery separately when the conversation uses email.

    Args:
        id (UUID):
        body (ReplyDecision):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ReplyProposal
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ReplyDecision,
) -> Response[Error | ReplyProposal]:
    """Approve or decline a proposed reply

     Record the eligible person's decision against the exact proposal and fingerprint. An approved reply
    can commit a shared message. Use the receipt to recover the message ID after an uncertain response
    and check delivery separately when the conversation uses email.

    Args:
        id (UUID):
        body (ReplyDecision):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ReplyProposal]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ReplyDecision,
) -> Error | ReplyProposal | None:
    """Approve or decline a proposed reply

     Record the eligible person's decision against the exact proposal and fingerprint. An approved reply
    can commit a shared message. Use the receipt to recover the message ID after an uncertain response
    and check delivery separately when the conversation uses email.

    Args:
        id (UUID):
        body (ReplyDecision):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ReplyProposal
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
