from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.ask_tradebird_input import AskTradebirdInput
from ...models.ask_tradebird_receipt import AskTradebirdReceipt
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    *,
    body: AskTradebirdInput,
    idempotency_key: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/assistant-conversations/ask",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AskTradebirdReceipt | Error:
    if response.status_code == 202:
        response_202 = AskTradebirdReceipt.from_dict(response.json())

        return response_202

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AskTradebirdReceipt | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AskTradebirdInput,
    idempotency_key: str,
) -> Response[AskTradebirdReceipt | Error]:
    """Ask Tradebird

     Start or continue a private assistant conversation. Omit `conversation_id` to start a new
    conversation, or use an ID from [List assistant conversations](#tag/assistant-
    conversations/GET/workspace/assistant-conversations) to continue. Requires `conversations:read`,
    `conversations:write`, `agents:read`, and `agents:write` with current access.

    Save the response `conversation_id` and `agent_run_id`. Use [Get an agent run](#tag/agent-
    runs/GET/workspace/agent-runs/{agent_run_id}) to follow the run and [List assistant conversation
    messages](#tag/assistant-conversations/GET/workspace/assistant-conversations/{id}/messages) to read
    saved messages. After a lost response, reuse the same `Idempotency-Key` and input so the message is
    only submitted once. Retries return the same conversation and run IDs with the current run status
    and the answer when available. Changed input under the same key returns `409`.

    Args:
        idempotency_key (str):
        body (AskTradebirdInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AskTradebirdReceipt | Error]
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
    body: AskTradebirdInput,
    idempotency_key: str,
) -> AskTradebirdReceipt | Error | None:
    """Ask Tradebird

     Start or continue a private assistant conversation. Omit `conversation_id` to start a new
    conversation, or use an ID from [List assistant conversations](#tag/assistant-
    conversations/GET/workspace/assistant-conversations) to continue. Requires `conversations:read`,
    `conversations:write`, `agents:read`, and `agents:write` with current access.

    Save the response `conversation_id` and `agent_run_id`. Use [Get an agent run](#tag/agent-
    runs/GET/workspace/agent-runs/{agent_run_id}) to follow the run and [List assistant conversation
    messages](#tag/assistant-conversations/GET/workspace/assistant-conversations/{id}/messages) to read
    saved messages. After a lost response, reuse the same `Idempotency-Key` and input so the message is
    only submitted once. Retries return the same conversation and run IDs with the current run status
    and the answer when available. Changed input under the same key returns `409`.

    Args:
        idempotency_key (str):
        body (AskTradebirdInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AskTradebirdReceipt | Error
    """

    return sync_detailed(
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AskTradebirdInput,
    idempotency_key: str,
) -> Response[AskTradebirdReceipt | Error]:
    """Ask Tradebird

     Start or continue a private assistant conversation. Omit `conversation_id` to start a new
    conversation, or use an ID from [List assistant conversations](#tag/assistant-
    conversations/GET/workspace/assistant-conversations) to continue. Requires `conversations:read`,
    `conversations:write`, `agents:read`, and `agents:write` with current access.

    Save the response `conversation_id` and `agent_run_id`. Use [Get an agent run](#tag/agent-
    runs/GET/workspace/agent-runs/{agent_run_id}) to follow the run and [List assistant conversation
    messages](#tag/assistant-conversations/GET/workspace/assistant-conversations/{id}/messages) to read
    saved messages. After a lost response, reuse the same `Idempotency-Key` and input so the message is
    only submitted once. Retries return the same conversation and run IDs with the current run status
    and the answer when available. Changed input under the same key returns `409`.

    Args:
        idempotency_key (str):
        body (AskTradebirdInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AskTradebirdReceipt | Error]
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
    body: AskTradebirdInput,
    idempotency_key: str,
) -> AskTradebirdReceipt | Error | None:
    """Ask Tradebird

     Start or continue a private assistant conversation. Omit `conversation_id` to start a new
    conversation, or use an ID from [List assistant conversations](#tag/assistant-
    conversations/GET/workspace/assistant-conversations) to continue. Requires `conversations:read`,
    `conversations:write`, `agents:read`, and `agents:write` with current access.

    Save the response `conversation_id` and `agent_run_id`. Use [Get an agent run](#tag/agent-
    runs/GET/workspace/agent-runs/{agent_run_id}) to follow the run and [List assistant conversation
    messages](#tag/assistant-conversations/GET/workspace/assistant-conversations/{id}/messages) to read
    saved messages. After a lost response, reuse the same `Idempotency-Key` and input so the message is
    only submitted once. Retries return the same conversation and run IDs with the current run status
    and the answer when available. Changed input under the same key returns `409`.

    Args:
        idempotency_key (str):
        body (AskTradebirdInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AskTradebirdReceipt | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
