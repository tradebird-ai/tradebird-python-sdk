from http import HTTPStatus
from io import BytesIO
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...types import File, Response


def _get_kwargs(
    id: UUID,
    file_id: UUID,
    *,
    x_tenant_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Tenant-Id"] = x_tenant_id

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspace/knowledge/received/{id}/files/{file_id}".format(
            id=quote(str(id), safe=""),
            file_id=quote(str(file_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | File:
    if response.status_code == 200:
        response_200 = File(payload=BytesIO(response.content))

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | File]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    file_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_tenant_id: str,
) -> Response[Error | File]:
    """Download received knowledge file

     Download one immutable version file from a currently authorized received disclosure. Requires the
    same knowledge/share/conversation permissions as reading the disclosure. The approved display name
    is used; private source filenames and storage URLs are never returned.

    Args:
        id (UUID):
        file_id (UUID):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | File]
    """

    kwargs = _get_kwargs(
        id=id,
        file_id=file_id,
        x_tenant_id=x_tenant_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    file_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_tenant_id: str,
) -> Error | File | None:
    """Download received knowledge file

     Download one immutable version file from a currently authorized received disclosure. Requires the
    same knowledge/share/conversation permissions as reading the disclosure. The approved display name
    is used; private source filenames and storage URLs are never returned.

    Args:
        id (UUID):
        file_id (UUID):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | File
    """

    return sync_detailed(
        id=id,
        file_id=file_id,
        client=client,
        x_tenant_id=x_tenant_id,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    file_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_tenant_id: str,
) -> Response[Error | File]:
    """Download received knowledge file

     Download one immutable version file from a currently authorized received disclosure. Requires the
    same knowledge/share/conversation permissions as reading the disclosure. The approved display name
    is used; private source filenames and storage URLs are never returned.

    Args:
        id (UUID):
        file_id (UUID):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | File]
    """

    kwargs = _get_kwargs(
        id=id,
        file_id=file_id,
        x_tenant_id=x_tenant_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    file_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_tenant_id: str,
) -> Error | File | None:
    """Download received knowledge file

     Download one immutable version file from a currently authorized received disclosure. Requires the
    same knowledge/share/conversation permissions as reading the disclosure. The approved display name
    is used; private source filenames and storage URLs are never returned.

    Args:
        id (UUID):
        file_id (UUID):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | File
    """

    return (
        await asyncio_detailed(
            id=id,
            file_id=file_id,
            client=client,
            x_tenant_id=x_tenant_id,
        )
    ).parsed
