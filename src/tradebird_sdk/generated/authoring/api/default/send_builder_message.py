from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.coding_request import CodingRequest
from ...models.error import Error
from ...models.submit_coding_request import SubmitCodingRequest
from ...types import Response


def _get_kwargs(
    project_id: UUID,
    builder_conversation_id: UUID,
    *,
    body: SubmitCodingRequest,
    idempotency_key: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/agent-projects/{project_id}/builder-conversations/{builder_conversation_id}/turns".format(
            project_id=quote(str(project_id), safe=""),
            builder_conversation_id=quote(str(builder_conversation_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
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
    *,
    client: AuthenticatedClient | Client,
    body: SubmitCodingRequest,
    idempotency_key: str,
) -> Response[CodingRequest | Error]:
    """Start a builder turn

     Submit a prompt in an existing builder conversation using the current editor generation. The
    response `id` is the `builder_turn_id`. Use [Get a builder turn](#tag/builder-
    conversations/GET/workspace/agent-projects/{project_id}/builder-
    conversations/{builder_conversation_id}/turns/{builder_turn_id}) to follow its progress and [List
    builder conversation events](#tag/builder-conversations/GET/workspace/agent-
    projects/{project_id}/builder-conversations/{builder_conversation_id}/events) for recorded activity.

    Reuse the original `Idempotency-Key`, prompt, and editor generation after an uncertain response. A
    successful retry returns the same turn's current state.

    Args:
        project_id (UUID):
        builder_conversation_id (UUID):
        idempotency_key (str):
        body (SubmitCodingRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CodingRequest | Error]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        builder_conversation_id=builder_conversation_id,
        body=body,
        idempotency_key=idempotency_key,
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
    body: SubmitCodingRequest,
    idempotency_key: str,
) -> CodingRequest | Error | None:
    """Start a builder turn

     Submit a prompt in an existing builder conversation using the current editor generation. The
    response `id` is the `builder_turn_id`. Use [Get a builder turn](#tag/builder-
    conversations/GET/workspace/agent-projects/{project_id}/builder-
    conversations/{builder_conversation_id}/turns/{builder_turn_id}) to follow its progress and [List
    builder conversation events](#tag/builder-conversations/GET/workspace/agent-
    projects/{project_id}/builder-conversations/{builder_conversation_id}/events) for recorded activity.

    Reuse the original `Idempotency-Key`, prompt, and editor generation after an uncertain response. A
    successful retry returns the same turn's current state.

    Args:
        project_id (UUID):
        builder_conversation_id (UUID):
        idempotency_key (str):
        body (SubmitCodingRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CodingRequest | Error
    """

    return sync_detailed(
        project_id=project_id,
        builder_conversation_id=builder_conversation_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    project_id: UUID,
    builder_conversation_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: SubmitCodingRequest,
    idempotency_key: str,
) -> Response[CodingRequest | Error]:
    """Start a builder turn

     Submit a prompt in an existing builder conversation using the current editor generation. The
    response `id` is the `builder_turn_id`. Use [Get a builder turn](#tag/builder-
    conversations/GET/workspace/agent-projects/{project_id}/builder-
    conversations/{builder_conversation_id}/turns/{builder_turn_id}) to follow its progress and [List
    builder conversation events](#tag/builder-conversations/GET/workspace/agent-
    projects/{project_id}/builder-conversations/{builder_conversation_id}/events) for recorded activity.

    Reuse the original `Idempotency-Key`, prompt, and editor generation after an uncertain response. A
    successful retry returns the same turn's current state.

    Args:
        project_id (UUID):
        builder_conversation_id (UUID):
        idempotency_key (str):
        body (SubmitCodingRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CodingRequest | Error]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        builder_conversation_id=builder_conversation_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_id: UUID,
    builder_conversation_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: SubmitCodingRequest,
    idempotency_key: str,
) -> CodingRequest | Error | None:
    """Start a builder turn

     Submit a prompt in an existing builder conversation using the current editor generation. The
    response `id` is the `builder_turn_id`. Use [Get a builder turn](#tag/builder-
    conversations/GET/workspace/agent-projects/{project_id}/builder-
    conversations/{builder_conversation_id}/turns/{builder_turn_id}) to follow its progress and [List
    builder conversation events](#tag/builder-conversations/GET/workspace/agent-
    projects/{project_id}/builder-conversations/{builder_conversation_id}/events) for recorded activity.

    Reuse the original `Idempotency-Key`, prompt, and editor generation after an uncertain response. A
    successful retry returns the same turn's current state.

    Args:
        project_id (UUID):
        builder_conversation_id (UUID):
        idempotency_key (str):
        body (SubmitCodingRequest):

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
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
