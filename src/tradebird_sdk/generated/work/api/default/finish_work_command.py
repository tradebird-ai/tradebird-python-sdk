from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.work_command import WorkCommand
from ...models.work_command_result import WorkCommandResult
from ...types import Response


def _get_kwargs(
    attempt_id: UUID,
    command_id: UUID,
    *,
    body: WorkCommandResult,
    idempotency_key: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/runner/work/attempts/{attempt_id}/commands/{command_id}/result".format(
            attempt_id=quote(str(attempt_id), safe=""),
            command_id=quote(str(command_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | WorkCommand:
    if response.status_code == 200:
        response_200 = WorkCommand.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | WorkCommand]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    attempt_id: UUID,
    command_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: WorkCommandResult,
    idempotency_key: str,
) -> Response[Error | WorkCommand]:
    """
    Args:
        attempt_id (UUID):
        command_id (UUID):
        idempotency_key (str):
        body (WorkCommandResult):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WorkCommand]
    """

    kwargs = _get_kwargs(
        attempt_id=attempt_id,
        command_id=command_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    attempt_id: UUID,
    command_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: WorkCommandResult,
    idempotency_key: str,
) -> Error | WorkCommand | None:
    """
    Args:
        attempt_id (UUID):
        command_id (UUID):
        idempotency_key (str):
        body (WorkCommandResult):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WorkCommand
    """

    return sync_detailed(
        attempt_id=attempt_id,
        command_id=command_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    attempt_id: UUID,
    command_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: WorkCommandResult,
    idempotency_key: str,
) -> Response[Error | WorkCommand]:
    """
    Args:
        attempt_id (UUID):
        command_id (UUID):
        idempotency_key (str):
        body (WorkCommandResult):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WorkCommand]
    """

    kwargs = _get_kwargs(
        attempt_id=attempt_id,
        command_id=command_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    attempt_id: UUID,
    command_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: WorkCommandResult,
    idempotency_key: str,
) -> Error | WorkCommand | None:
    """
    Args:
        attempt_id (UUID):
        command_id (UUID):
        idempotency_key (str):
        body (WorkCommandResult):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WorkCommand
    """

    return (
        await asyncio_detailed(
            attempt_id=attempt_id,
            command_id=command_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
