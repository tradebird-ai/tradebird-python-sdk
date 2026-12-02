from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.work_diagnostic_batch import WorkDiagnosticBatch
from ...models.work_diagnostic_receipt import WorkDiagnosticReceipt
from ...types import Response


def _get_kwargs(
    attempt_id: UUID,
    *,
    body: WorkDiagnosticBatch,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/runner/work/attempts/{attempt_id}/diagnostics".format(
            attempt_id=quote(str(attempt_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | WorkDiagnosticReceipt:
    if response.status_code == 200:
        response_200 = WorkDiagnosticReceipt.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | WorkDiagnosticReceipt]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    attempt_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: WorkDiagnosticBatch,
) -> Response[Error | WorkDiagnosticReceipt]:
    """
    Args:
        attempt_id (UUID):
        body (WorkDiagnosticBatch):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WorkDiagnosticReceipt]
    """

    kwargs = _get_kwargs(
        attempt_id=attempt_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    attempt_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: WorkDiagnosticBatch,
) -> Error | WorkDiagnosticReceipt | None:
    """
    Args:
        attempt_id (UUID):
        body (WorkDiagnosticBatch):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WorkDiagnosticReceipt
    """

    return sync_detailed(
        attempt_id=attempt_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    attempt_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: WorkDiagnosticBatch,
) -> Response[Error | WorkDiagnosticReceipt]:
    """
    Args:
        attempt_id (UUID):
        body (WorkDiagnosticBatch):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WorkDiagnosticReceipt]
    """

    kwargs = _get_kwargs(
        attempt_id=attempt_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    attempt_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: WorkDiagnosticBatch,
) -> Error | WorkDiagnosticReceipt | None:
    """
    Args:
        attempt_id (UUID):
        body (WorkDiagnosticBatch):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WorkDiagnosticReceipt
    """

    return (
        await asyncio_detailed(
            attempt_id=attempt_id,
            client=client,
            body=body,
        )
    ).parsed
