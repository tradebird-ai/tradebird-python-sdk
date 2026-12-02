from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.source_maintenance import SourceMaintenance
from ...types import Response


def _get_kwargs(
    source_id: UUID,
    *,
    x_tenant_id: str,
    idempotency_key: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Tenant-Id"] = x_tenant_id

    headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/knowledge/{source_id}/maintenance/check".format(
            source_id=quote(str(source_id), safe=""),
        ),
    }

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
    x_tenant_id: str,
    idempotency_key: str,
) -> Response[Error | SourceMaintenance]:
    """Check a maintained knowledge source

     Request a check for updates to the selected source. Use [Get a maintained knowledge
    source](#tag/knowledge-and-files/GET/workspace/knowledge/{source_id}/maintenance) to read the
    source's current state.

    Args:
        source_id (UUID):
        x_tenant_id (str):
        idempotency_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SourceMaintenance]
    """

    kwargs = _get_kwargs(
        source_id=source_id,
        x_tenant_id=x_tenant_id,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    source_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_tenant_id: str,
    idempotency_key: str,
) -> Error | SourceMaintenance | None:
    """Check a maintained knowledge source

     Request a check for updates to the selected source. Use [Get a maintained knowledge
    source](#tag/knowledge-and-files/GET/workspace/knowledge/{source_id}/maintenance) to read the
    source's current state.

    Args:
        source_id (UUID):
        x_tenant_id (str):
        idempotency_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SourceMaintenance
    """

    return sync_detailed(
        source_id=source_id,
        client=client,
        x_tenant_id=x_tenant_id,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    source_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_tenant_id: str,
    idempotency_key: str,
) -> Response[Error | SourceMaintenance]:
    """Check a maintained knowledge source

     Request a check for updates to the selected source. Use [Get a maintained knowledge
    source](#tag/knowledge-and-files/GET/workspace/knowledge/{source_id}/maintenance) to read the
    source's current state.

    Args:
        source_id (UUID):
        x_tenant_id (str):
        idempotency_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SourceMaintenance]
    """

    kwargs = _get_kwargs(
        source_id=source_id,
        x_tenant_id=x_tenant_id,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    source_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_tenant_id: str,
    idempotency_key: str,
) -> Error | SourceMaintenance | None:
    """Check a maintained knowledge source

     Request a check for updates to the selected source. Use [Get a maintained knowledge
    source](#tag/knowledge-and-files/GET/workspace/knowledge/{source_id}/maintenance) to read the
    source's current state.

    Args:
        source_id (UUID):
        x_tenant_id (str):
        idempotency_key (str):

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
            x_tenant_id=x_tenant_id,
            idempotency_key=idempotency_key,
        )
    ).parsed
