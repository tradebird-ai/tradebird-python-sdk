from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.work_file import WorkFile
from ...types import Response


def _get_kwargs(
    attempt_id: UUID,
    file_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/runner/work/attempts/{attempt_id}/files/{file_id}/deliver".format(
            attempt_id=quote(str(attempt_id), safe=""),
            file_id=quote(str(file_id), safe=""),
        ),
    }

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
    file_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | WorkFile]:
    """
    Args:
        attempt_id (UUID):
        file_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WorkFile]
    """

    kwargs = _get_kwargs(
        attempt_id=attempt_id,
        file_id=file_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    attempt_id: UUID,
    file_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Error | WorkFile | None:
    """
    Args:
        attempt_id (UUID):
        file_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WorkFile
    """

    return sync_detailed(
        attempt_id=attempt_id,
        file_id=file_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    attempt_id: UUID,
    file_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | WorkFile]:
    """
    Args:
        attempt_id (UUID):
        file_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WorkFile]
    """

    kwargs = _get_kwargs(
        attempt_id=attempt_id,
        file_id=file_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    attempt_id: UUID,
    file_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Error | WorkFile | None:
    """
    Args:
        attempt_id (UUID):
        file_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WorkFile
    """

    return (
        await asyncio_detailed(
            attempt_id=attempt_id,
            file_id=file_id,
            client=client,
        )
    ).parsed
