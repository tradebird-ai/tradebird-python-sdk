from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.work import Work
from ...models.work_response import WorkResponse
from ...types import Response


def _get_kwargs(
    agent_run_id: UUID,
    *,
    body: WorkResponse,
    idempotency_key: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/agent-runs/{agent_run_id}/responses".format(
            agent_run_id=quote(str(agent_run_id), safe=""),
        ),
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
    agent_run_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: WorkResponse,
    idempotency_key: str,
) -> Response[Error | Work]:
    """Answer an agent run question

     Use the run `id` and the question's `id` from `pending` or `input_requests` in [Get an agent
    run](#tag/agent-runs/GET/workspace/agent-runs/{agent_run_id}). Submit an answer as an authorized
    person and read the returned run for its new state. For an optional question, send `skipped: true`
    and an empty `answer`.

    For a proposed action, the assigned reviewer can [review the exact action](#tag/agent-
    runs/GET/workspace/agent-runs/{agent_run_id}/approvals/{request_id}) and [record a
    decision](#tag/agent-runs/POST/workspace/agent-runs/{agent_run_id}/approvals/{request_id}).
    Connection requests use secure setup. If your question response is lost, retry with the same body
    and `Idempotency-Key` to retrieve the run's current state.

    Args:
        agent_run_id (UUID):
        idempotency_key (str):
        body (WorkResponse):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Work]
    """

    kwargs = _get_kwargs(
        agent_run_id=agent_run_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    agent_run_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: WorkResponse,
    idempotency_key: str,
) -> Error | Work | None:
    """Answer an agent run question

     Use the run `id` and the question's `id` from `pending` or `input_requests` in [Get an agent
    run](#tag/agent-runs/GET/workspace/agent-runs/{agent_run_id}). Submit an answer as an authorized
    person and read the returned run for its new state. For an optional question, send `skipped: true`
    and an empty `answer`.

    For a proposed action, the assigned reviewer can [review the exact action](#tag/agent-
    runs/GET/workspace/agent-runs/{agent_run_id}/approvals/{request_id}) and [record a
    decision](#tag/agent-runs/POST/workspace/agent-runs/{agent_run_id}/approvals/{request_id}).
    Connection requests use secure setup. If your question response is lost, retry with the same body
    and `Idempotency-Key` to retrieve the run's current state.

    Args:
        agent_run_id (UUID):
        idempotency_key (str):
        body (WorkResponse):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Work
    """

    return sync_detailed(
        agent_run_id=agent_run_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    agent_run_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: WorkResponse,
    idempotency_key: str,
) -> Response[Error | Work]:
    """Answer an agent run question

     Use the run `id` and the question's `id` from `pending` or `input_requests` in [Get an agent
    run](#tag/agent-runs/GET/workspace/agent-runs/{agent_run_id}). Submit an answer as an authorized
    person and read the returned run for its new state. For an optional question, send `skipped: true`
    and an empty `answer`.

    For a proposed action, the assigned reviewer can [review the exact action](#tag/agent-
    runs/GET/workspace/agent-runs/{agent_run_id}/approvals/{request_id}) and [record a
    decision](#tag/agent-runs/POST/workspace/agent-runs/{agent_run_id}/approvals/{request_id}).
    Connection requests use secure setup. If your question response is lost, retry with the same body
    and `Idempotency-Key` to retrieve the run's current state.

    Args:
        agent_run_id (UUID):
        idempotency_key (str):
        body (WorkResponse):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Work]
    """

    kwargs = _get_kwargs(
        agent_run_id=agent_run_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    agent_run_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: WorkResponse,
    idempotency_key: str,
) -> Error | Work | None:
    """Answer an agent run question

     Use the run `id` and the question's `id` from `pending` or `input_requests` in [Get an agent
    run](#tag/agent-runs/GET/workspace/agent-runs/{agent_run_id}). Submit an answer as an authorized
    person and read the returned run for its new state. For an optional question, send `skipped: true`
    and an empty `answer`.

    For a proposed action, the assigned reviewer can [review the exact action](#tag/agent-
    runs/GET/workspace/agent-runs/{agent_run_id}/approvals/{request_id}) and [record a
    decision](#tag/agent-runs/POST/workspace/agent-runs/{agent_run_id}/approvals/{request_id}).
    Connection requests use secure setup. If your question response is lost, retry with the same body
    and `Idempotency-Key` to retrieve the run's current state.

    Args:
        agent_run_id (UUID):
        idempotency_key (str):
        body (WorkResponse):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Work
    """

    return (
        await asyncio_detailed(
            agent_run_id=agent_run_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
