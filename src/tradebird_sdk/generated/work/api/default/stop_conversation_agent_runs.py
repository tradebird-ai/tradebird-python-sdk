from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.work_list import WorkList
from ...types import Response


def _get_kwargs(
    conversation_id: UUID,
    *,
    idempotency_key: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/conversations/{conversation_id}/agent-runs/stop".format(
            conversation_id=quote(str(conversation_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | WorkList:
    if response.status_code == 200:
        response_200 = WorkList.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | WorkList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    conversation_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    idempotency_key: str,
) -> Response[Error | WorkList]:
    """Stop runs in an assistant conversation

     Stop eligible runs in the assistant conversation for the authorized person. The first response lists
    runs it stopped. A replay with the same `Idempotency-Key` returns an empty list and does not stop
    runs started later. Use [List agent runs](#tag/agent-runs/GET/workspace/agent-runs) with the
    conversation ID to check current state.

    Args:
        conversation_id (UUID):
        idempotency_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WorkList]
    """

    kwargs = _get_kwargs(
        conversation_id=conversation_id,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    conversation_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    idempotency_key: str,
) -> Error | WorkList | None:
    """Stop runs in an assistant conversation

     Stop eligible runs in the assistant conversation for the authorized person. The first response lists
    runs it stopped. A replay with the same `Idempotency-Key` returns an empty list and does not stop
    runs started later. Use [List agent runs](#tag/agent-runs/GET/workspace/agent-runs) with the
    conversation ID to check current state.

    Args:
        conversation_id (UUID):
        idempotency_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WorkList
    """

    return sync_detailed(
        conversation_id=conversation_id,
        client=client,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    conversation_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    idempotency_key: str,
) -> Response[Error | WorkList]:
    """Stop runs in an assistant conversation

     Stop eligible runs in the assistant conversation for the authorized person. The first response lists
    runs it stopped. A replay with the same `Idempotency-Key` returns an empty list and does not stop
    runs started later. Use [List agent runs](#tag/agent-runs/GET/workspace/agent-runs) with the
    conversation ID to check current state.

    Args:
        conversation_id (UUID):
        idempotency_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WorkList]
    """

    kwargs = _get_kwargs(
        conversation_id=conversation_id,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    conversation_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    idempotency_key: str,
) -> Error | WorkList | None:
    """Stop runs in an assistant conversation

     Stop eligible runs in the assistant conversation for the authorized person. The first response lists
    runs it stopped. A replay with the same `Idempotency-Key` returns an empty list and does not stop
    runs started later. Use [List agent runs](#tag/agent-runs/GET/workspace/agent-runs) with the
    conversation ID to check current state.

    Args:
        conversation_id (UUID):
        idempotency_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WorkList
    """

    return (
        await asyncio_detailed(
            conversation_id=conversation_id,
            client=client,
            idempotency_key=idempotency_key,
        )
    ).parsed
