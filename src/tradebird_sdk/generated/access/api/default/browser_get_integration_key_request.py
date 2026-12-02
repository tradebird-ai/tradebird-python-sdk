from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.key_request_status import KeyRequestStatus
from ...types import Response


def _get_kwargs(
    id: UUID,
    *,
    x_tenant_id: UUID,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Tenant-Id"] = x_tenant_id

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/settings/integrations/api-key-requests/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | KeyRequestStatus:
    if response.status_code == 200:
        response_200 = KeyRequestStatus.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | KeyRequestStatus]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_tenant_id: UUID,
) -> Response[Error | KeyRequestStatus]:
    """Read requested permissions and one-time claim status. Only the requesting credential or the selected
    browser recipient may read this request. A claimed secret cannot be retrieved again; revoke the
    resulting key if its response was lost.

    Args:
        id (UUID):
        x_tenant_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | KeyRequestStatus]
    """

    kwargs = _get_kwargs(
        id=id,
        x_tenant_id=x_tenant_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_tenant_id: UUID,
) -> Error | KeyRequestStatus | None:
    """Read requested permissions and one-time claim status. Only the requesting credential or the selected
    browser recipient may read this request. A claimed secret cannot be retrieved again; revoke the
    resulting key if its response was lost.

    Args:
        id (UUID):
        x_tenant_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | KeyRequestStatus
    """

    return sync_detailed(
        id=id,
        client=client,
        x_tenant_id=x_tenant_id,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_tenant_id: UUID,
) -> Response[Error | KeyRequestStatus]:
    """Read requested permissions and one-time claim status. Only the requesting credential or the selected
    browser recipient may read this request. A claimed secret cannot be retrieved again; revoke the
    resulting key if its response was lost.

    Args:
        id (UUID):
        x_tenant_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | KeyRequestStatus]
    """

    kwargs = _get_kwargs(
        id=id,
        x_tenant_id=x_tenant_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_tenant_id: UUID,
) -> Error | KeyRequestStatus | None:
    """Read requested permissions and one-time claim status. Only the requesting credential or the selected
    browser recipient may read this request. A claimed secret cannot be retrieved again; revoke the
    resulting key if its response was lost.

    Args:
        id (UUID):
        x_tenant_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | KeyRequestStatus
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            x_tenant_id=x_tenant_id,
        )
    ).parsed
