from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.change_source_maintenance import ChangeSourceMaintenance
from ...models.error import Error
from ...models.source_maintenance import SourceMaintenance
from ...types import Response


def _get_kwargs(
    source_id: UUID,
    *,
    body: ChangeSourceMaintenance,
    x_tenant_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Tenant-Id"] = x_tenant_id

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v1/workspace/knowledge/{source_id}/maintenance".format(
            source_id=quote(str(source_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | SourceMaintenance:
    if response.status_code == 200:
        response_200 = SourceMaintenance.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | SourceMaintenance]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    source_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ChangeSourceMaintenance,
    x_tenant_id: str,
) -> Response[Error | SourceMaintenance]:
    """Pause, resume, or disconnect a maintained source

     Pause, resume or disconnect with current source-write authority and exact revision. Selection
    widening creates a new source.

    Args:
        source_id (UUID):
        x_tenant_id (str):
        body (ChangeSourceMaintenance):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SourceMaintenance]
    """

    kwargs = _get_kwargs(
        source_id=source_id,
        body=body,
        x_tenant_id=x_tenant_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    source_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ChangeSourceMaintenance,
    x_tenant_id: str,
) -> Error | SourceMaintenance | None:
    """Pause, resume, or disconnect a maintained source

     Pause, resume or disconnect with current source-write authority and exact revision. Selection
    widening creates a new source.

    Args:
        source_id (UUID):
        x_tenant_id (str):
        body (ChangeSourceMaintenance):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SourceMaintenance
    """

    return sync_detailed(
        source_id=source_id,
        client=client,
        body=body,
        x_tenant_id=x_tenant_id,
    ).parsed


async def asyncio_detailed(
    source_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ChangeSourceMaintenance,
    x_tenant_id: str,
) -> Response[Error | SourceMaintenance]:
    """Pause, resume, or disconnect a maintained source

     Pause, resume or disconnect with current source-write authority and exact revision. Selection
    widening creates a new source.

    Args:
        source_id (UUID):
        x_tenant_id (str):
        body (ChangeSourceMaintenance):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SourceMaintenance]
    """

    kwargs = _get_kwargs(
        source_id=source_id,
        body=body,
        x_tenant_id=x_tenant_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    source_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ChangeSourceMaintenance,
    x_tenant_id: str,
) -> Error | SourceMaintenance | None:
    """Pause, resume, or disconnect a maintained source

     Pause, resume or disconnect with current source-write authority and exact revision. Selection
    widening creates a new source.

    Args:
        source_id (UUID):
        x_tenant_id (str):
        body (ChangeSourceMaintenance):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SourceMaintenance
    """

    return (
        await asyncio_detailed(
            source_id=source_id,
            client=client,
            body=body,
            x_tenant_id=x_tenant_id,
        )
    ).parsed
