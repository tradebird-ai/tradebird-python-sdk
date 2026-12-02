from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.create_agent_run_input import CreateAgentRunInput
from ...models.error import Error
from ...models.work import Work
from ...types import Response


def _get_kwargs(
    *,
    body: CreateAgentRunInput,
    idempotency_key: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/agent-runs",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | Work:
    if response.status_code == 200:
        response_200 = Work.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())

        return response_409

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | Work]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateAgentRunInput,
    idempotency_key: str,
) -> Response[Error | Work]:
    """Start an agent run

     Start a run of a published agent and return its current state. Get `agent_id` from [List
    agents](#tag/build-and-publish-agents/GET/workspace/agent-identities). You need `agents:write` and
    permission to use the agent. A standard agent can take a task in `arguments.text`. For a declared
    operation, send its `operation_key` and the arguments it expects.

    Save the response `id` and pass it as `agent_run_id` to [Get an agent run](#tag/agent-
    runs/GET/workspace/agent-runs/{agent_run_id}). A queued run has been accepted. Check its status for
    results or requests for input.

    If the response is lost, repeat the same request with the same `Idempotency-Key` and credential.
    Tradebird returns the same run with its current state. Changed input under the same key returns
    `409`. Use a new key to start a separate run.

    Args:
        idempotency_key (str):
        body (CreateAgentRunInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Work]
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
    body: CreateAgentRunInput,
    idempotency_key: str,
) -> Error | Work | None:
    """Start an agent run

     Start a run of a published agent and return its current state. Get `agent_id` from [List
    agents](#tag/build-and-publish-agents/GET/workspace/agent-identities). You need `agents:write` and
    permission to use the agent. A standard agent can take a task in `arguments.text`. For a declared
    operation, send its `operation_key` and the arguments it expects.

    Save the response `id` and pass it as `agent_run_id` to [Get an agent run](#tag/agent-
    runs/GET/workspace/agent-runs/{agent_run_id}). A queued run has been accepted. Check its status for
    results or requests for input.

    If the response is lost, repeat the same request with the same `Idempotency-Key` and credential.
    Tradebird returns the same run with its current state. Changed input under the same key returns
    `409`. Use a new key to start a separate run.

    Args:
        idempotency_key (str):
        body (CreateAgentRunInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Work
    """

    return sync_detailed(
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateAgentRunInput,
    idempotency_key: str,
) -> Response[Error | Work]:
    """Start an agent run

     Start a run of a published agent and return its current state. Get `agent_id` from [List
    agents](#tag/build-and-publish-agents/GET/workspace/agent-identities). You need `agents:write` and
    permission to use the agent. A standard agent can take a task in `arguments.text`. For a declared
    operation, send its `operation_key` and the arguments it expects.

    Save the response `id` and pass it as `agent_run_id` to [Get an agent run](#tag/agent-
    runs/GET/workspace/agent-runs/{agent_run_id}). A queued run has been accepted. Check its status for
    results or requests for input.

    If the response is lost, repeat the same request with the same `Idempotency-Key` and credential.
    Tradebird returns the same run with its current state. Changed input under the same key returns
    `409`. Use a new key to start a separate run.

    Args:
        idempotency_key (str):
        body (CreateAgentRunInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Work]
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
    body: CreateAgentRunInput,
    idempotency_key: str,
) -> Error | Work | None:
    """Start an agent run

     Start a run of a published agent and return its current state. Get `agent_id` from [List
    agents](#tag/build-and-publish-agents/GET/workspace/agent-identities). You need `agents:write` and
    permission to use the agent. A standard agent can take a task in `arguments.text`. For a declared
    operation, send its `operation_key` and the arguments it expects.

    Save the response `id` and pass it as `agent_run_id` to [Get an agent run](#tag/agent-
    runs/GET/workspace/agent-runs/{agent_run_id}). A queued run has been accepted. Check its status for
    results or requests for input.

    If the response is lost, repeat the same request with the same `Idempotency-Key` and credential.
    Tradebird returns the same run with its current state. Changed input under the same key returns
    `409`. Use a new key to start a separate run.

    Args:
        idempotency_key (str):
        body (CreateAgentRunInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Work
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
