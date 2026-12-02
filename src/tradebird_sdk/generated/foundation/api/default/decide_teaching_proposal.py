from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.decide_teaching_proposal import DecideTeachingProposal
from ...models.error import Error
from ...models.teaching_conversation import TeachingConversation
from ...types import Response


def _get_kwargs(
    conversation_id: UUID,
    proposal_id: UUID,
    *,
    body: DecideTeachingProposal,
    idempotency_key: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/teaching/{conversation_id}/proposals/{proposal_id}".format(
            conversation_id=quote(str(conversation_id), safe=""),
            proposal_id=quote(str(proposal_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | TeachingConversation:
    if response.status_code == 200:
        response_200 = TeachingConversation.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | TeachingConversation]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    conversation_id: UUID,
    proposal_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: DecideTeachingProposal,
    idempotency_key: str,
) -> Response[Error | TeachingConversation]:
    """Decide teaching proposal

    Args:
        conversation_id (UUID):
        proposal_id (UUID):
        idempotency_key (str):
        body (DecideTeachingProposal):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | TeachingConversation]
    """

    kwargs = _get_kwargs(
        conversation_id=conversation_id,
        proposal_id=proposal_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    conversation_id: UUID,
    proposal_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: DecideTeachingProposal,
    idempotency_key: str,
) -> Error | TeachingConversation | None:
    """Decide teaching proposal

    Args:
        conversation_id (UUID):
        proposal_id (UUID):
        idempotency_key (str):
        body (DecideTeachingProposal):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | TeachingConversation
    """

    return sync_detailed(
        conversation_id=conversation_id,
        proposal_id=proposal_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    conversation_id: UUID,
    proposal_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: DecideTeachingProposal,
    idempotency_key: str,
) -> Response[Error | TeachingConversation]:
    """Decide teaching proposal

    Args:
        conversation_id (UUID):
        proposal_id (UUID):
        idempotency_key (str):
        body (DecideTeachingProposal):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | TeachingConversation]
    """

    kwargs = _get_kwargs(
        conversation_id=conversation_id,
        proposal_id=proposal_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    conversation_id: UUID,
    proposal_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: DecideTeachingProposal,
    idempotency_key: str,
) -> Error | TeachingConversation | None:
    """Decide teaching proposal

    Args:
        conversation_id (UUID):
        proposal_id (UUID):
        idempotency_key (str):
        body (DecideTeachingProposal):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | TeachingConversation
    """

    return (
        await asyncio_detailed(
            conversation_id=conversation_id,
            proposal_id=proposal_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
