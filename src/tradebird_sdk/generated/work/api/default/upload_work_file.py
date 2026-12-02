from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.work_file import WorkFile
from ...types import File, Response


def _get_kwargs(
    attempt_id: UUID,
    *,
    body: File,
    idempotency_key: str,
    x_file_name: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    headers["X-File-Name"] = x_file_name

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/runner/work/attempts/{attempt_id}/files".format(
            attempt_id=quote(str(attempt_id), safe=""),
        ),
    }

    _kwargs["content"] = body.payload.read()
    headers["Content-Type"] = "application/octet-stream"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | WorkFile:
    if response.status_code == 200:
        response_200 = WorkFile.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | WorkFile]:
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
    body: File,
    idempotency_key: str,
    x_file_name: str,
) -> Response[Error | WorkFile]:
    """
    Args:
        attempt_id (UUID):
        idempotency_key (str):
        x_file_name (str):
        body (File):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WorkFile]
    """

    kwargs = _get_kwargs(
        attempt_id=attempt_id,
        body=body,
        idempotency_key=idempotency_key,
        x_file_name=x_file_name,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    attempt_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: File,
    idempotency_key: str,
    x_file_name: str,
) -> Error | WorkFile | None:
    """
    Args:
        attempt_id (UUID):
        idempotency_key (str):
        x_file_name (str):
        body (File):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WorkFile
    """

    return sync_detailed(
        attempt_id=attempt_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
        x_file_name=x_file_name,
    ).parsed


async def asyncio_detailed(
    attempt_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: File,
    idempotency_key: str,
    x_file_name: str,
) -> Response[Error | WorkFile]:
    """
    Args:
        attempt_id (UUID):
        idempotency_key (str):
        x_file_name (str):
        body (File):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WorkFile]
    """

    kwargs = _get_kwargs(
        attempt_id=attempt_id,
        body=body,
        idempotency_key=idempotency_key,
        x_file_name=x_file_name,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    attempt_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: File,
    idempotency_key: str,
    x_file_name: str,
) -> Error | WorkFile | None:
    """
    Args:
        attempt_id (UUID):
        idempotency_key (str):
        x_file_name (str):
        body (File):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WorkFile
    """

    return (
        await asyncio_detailed(
            attempt_id=attempt_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            x_file_name=x_file_name,
        )
    ).parsed
