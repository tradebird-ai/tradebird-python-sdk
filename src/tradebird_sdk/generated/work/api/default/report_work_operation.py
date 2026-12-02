from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.work_operation import WorkOperation
from ...models.work_operation_outcome import WorkOperationOutcome
from ...types import Response


def _get_kwargs(
    attempt_id: UUID,
    operation_id: UUID,
    *,
    body: WorkOperationOutcome,
    idempotency_key: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/runner/work/{attempt_id}/operations/{operation_id}/outcome".format(
            attempt_id=quote(str(attempt_id), safe=""),
            operation_id=quote(str(operation_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | WorkOperation:
    if response.status_code == 200:
        response_200 = WorkOperation.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | WorkOperation]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    attempt_id: UUID,
    operation_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: WorkOperationOutcome,
    idempotency_key: str,
) -> Response[Error | WorkOperation]:
    """
    Args:
        attempt_id (UUID):
        operation_id (UUID):
        idempotency_key (str):
        body (WorkOperationOutcome):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WorkOperation]
    """

    kwargs = _get_kwargs(
        attempt_id=attempt_id,
        operation_id=operation_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    attempt_id: UUID,
    operation_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: WorkOperationOutcome,
    idempotency_key: str,
) -> Error | WorkOperation | None:
    """
    Args:
        attempt_id (UUID):
        operation_id (UUID):
        idempotency_key (str):
        body (WorkOperationOutcome):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WorkOperation
    """

    return sync_detailed(
        attempt_id=attempt_id,
        operation_id=operation_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    attempt_id: UUID,
    operation_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: WorkOperationOutcome,
    idempotency_key: str,
) -> Response[Error | WorkOperation]:
    """
    Args:
        attempt_id (UUID):
        operation_id (UUID):
        idempotency_key (str):
        body (WorkOperationOutcome):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WorkOperation]
    """

    kwargs = _get_kwargs(
        attempt_id=attempt_id,
        operation_id=operation_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    attempt_id: UUID,
    operation_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: WorkOperationOutcome,
    idempotency_key: str,
) -> Error | WorkOperation | None:
    """
    Args:
        attempt_id (UUID):
        operation_id (UUID):
        idempotency_key (str):
        body (WorkOperationOutcome):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WorkOperation
    """

    return (
        await asyncio_detailed(
            attempt_id=attempt_id,
            operation_id=operation_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
