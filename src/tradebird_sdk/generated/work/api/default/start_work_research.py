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
    operation_id: UUID,
    *,
    idempotency_key: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/agent-runs/{agent_run_id}/research/{operation_id}/start".format(
            agent_run_id=quote(str(agent_run_id), safe=""),
            operation_id=quote(str(operation_id), safe=""),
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
    operation_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    idempotency_key: str,
) -> Response[Error | Work]:
    """Start research with approved inputs

     Use the prepared operation ID and the same run ID after the required approval. Check the returned
    run for progress and results.

    Args:
        agent_run_id (UUID):
        operation_id (UUID):
        idempotency_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Work]
    """

    kwargs = _get_kwargs(
        agent_run_id=agent_run_id,
        operation_id=operation_id,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    agent_run_id: UUID,
    operation_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    idempotency_key: str,
) -> Error | Work | None:
    """Start research with approved inputs

     Use the prepared operation ID and the same run ID after the required approval. Check the returned
    run for progress and results.

    Args:
        agent_run_id (UUID):
        operation_id (UUID):
        idempotency_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Work
    """

    return sync_detailed(
        agent_run_id=agent_run_id,
        operation_id=operation_id,
        client=client,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    agent_run_id: UUID,
    operation_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    idempotency_key: str,
) -> Response[Error | Work]:
    """Start research with approved inputs

     Use the prepared operation ID and the same run ID after the required approval. Check the returned
    run for progress and results.

    Args:
        agent_run_id (UUID):
        operation_id (UUID):
        idempotency_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Work]
    """

    kwargs = _get_kwargs(
        agent_run_id=agent_run_id,
        operation_id=operation_id,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    agent_run_id: UUID,
    operation_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    idempotency_key: str,
) -> Error | Work | None:
    """Start research with approved inputs

     Use the prepared operation ID and the same run ID after the required approval. Check the returned
    run for progress and results.

    Args:
        agent_run_id (UUID):
        operation_id (UUID):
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
            operation_id=operation_id,
            client=client,
            idempotency_key=idempotency_key,
        )
    ).parsed
