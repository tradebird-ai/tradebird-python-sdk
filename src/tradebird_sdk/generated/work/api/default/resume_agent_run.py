from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.work import Work
from ...types import Response


def _get_kwargs(
    agent_run_id: UUID,
    *,
    idempotency_key: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/agent-runs/{agent_run_id}/continue".format(
            agent_run_id=quote(str(agent_run_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | Work:
    if response.status_code == 200:
        response_200 = Work.from_dict(response.json())

        return response_200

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
    idempotency_key: str,
) -> Response[Error | Work]:
    """Resume an agent run

     Request continuation of a `cancelled` or `failed` run on its original revision. A run with
    unresolved effects or unusable saved state returns `409`. To answer a waiting run, respond to its
    pending question or approval instead.

    After an uncertain response, retry with the original `Idempotency-Key` to read the current state
    without queuing a second continuation. Follow [Get an agent run](#tag/agent-
    runs/GET/workspace/agent-runs/{agent_run_id}) for progress.

    Args:
        agent_run_id (UUID):
        idempotency_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Work]
    """

    kwargs = _get_kwargs(
        agent_run_id=agent_run_id,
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
    idempotency_key: str,
) -> Error | Work | None:
    """Resume an agent run

     Request continuation of a `cancelled` or `failed` run on its original revision. A run with
    unresolved effects or unusable saved state returns `409`. To answer a waiting run, respond to its
    pending question or approval instead.

    After an uncertain response, retry with the original `Idempotency-Key` to read the current state
    without queuing a second continuation. Follow [Get an agent run](#tag/agent-
    runs/GET/workspace/agent-runs/{agent_run_id}) for progress.

    Args:
        agent_run_id (UUID):
        idempotency_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Work
    """

    return sync_detailed(
        agent_run_id=agent_run_id,
        client=client,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    agent_run_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    idempotency_key: str,
) -> Response[Error | Work]:
    """Resume an agent run

     Request continuation of a `cancelled` or `failed` run on its original revision. A run with
    unresolved effects or unusable saved state returns `409`. To answer a waiting run, respond to its
    pending question or approval instead.

    After an uncertain response, retry with the original `Idempotency-Key` to read the current state
    without queuing a second continuation. Follow [Get an agent run](#tag/agent-
    runs/GET/workspace/agent-runs/{agent_run_id}) for progress.

    Args:
        agent_run_id (UUID):
        idempotency_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Work]
    """

    kwargs = _get_kwargs(
        agent_run_id=agent_run_id,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    agent_run_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    idempotency_key: str,
) -> Error | Work | None:
    """Resume an agent run

     Request continuation of a `cancelled` or `failed` run on its original revision. A run with
    unresolved effects or unusable saved state returns `409`. To answer a waiting run, respond to its
    pending question or approval instead.

    After an uncertain response, retry with the original `Idempotency-Key` to read the current state
    without queuing a second continuation. Follow [Get an agent run](#tag/agent-
    runs/GET/workspace/agent-runs/{agent_run_id}) for progress.

    Args:
        agent_run_id (UUID):
        idempotency_key (str):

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
            idempotency_key=idempotency_key,
        )
    ).parsed
