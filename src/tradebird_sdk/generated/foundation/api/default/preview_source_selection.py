from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.source_selection_preview import SourceSelectionPreview
from ...models.source_selection_request import SourceSelectionRequest
from ...types import Response


def _get_kwargs(
    *,
    body: SourceSelectionRequest,
    x_tenant_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Tenant-Id"] = x_tenant_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/knowledge/source-selection",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | SourceSelectionPreview:
    if response.status_code == 200:
        response_200 = SourceSelectionPreview.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | SourceSelectionPreview]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SourceSelectionRequest,
    x_tenant_id: str,
) -> Response[Error | SourceSelectionPreview]:
    """Preview a connected knowledge source

     Browse a bounded permitted location without importing or granting buyer access.

    Args:
        x_tenant_id (str):
        body (SourceSelectionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SourceSelectionPreview]
    """

    kwargs = _get_kwargs(
        body=body,
        x_tenant_id=x_tenant_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: SourceSelectionRequest,
    x_tenant_id: str,
) -> Error | SourceSelectionPreview | None:
    """Preview a connected knowledge source

     Browse a bounded permitted location without importing or granting buyer access.

    Args:
        x_tenant_id (str):
        body (SourceSelectionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SourceSelectionPreview
    """

    return sync_detailed(
        client=client,
        body=body,
        x_tenant_id=x_tenant_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SourceSelectionRequest,
    x_tenant_id: str,
) -> Response[Error | SourceSelectionPreview]:
    """Preview a connected knowledge source

     Browse a bounded permitted location without importing or granting buyer access.

    Args:
        x_tenant_id (str):
        body (SourceSelectionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SourceSelectionPreview]
    """

    kwargs = _get_kwargs(
        body=body,
        x_tenant_id=x_tenant_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: SourceSelectionRequest,
    x_tenant_id: str,
) -> Error | SourceSelectionPreview | None:
    """Preview a connected knowledge source

     Browse a bounded permitted location without importing or granting buyer access.

    Args:
        x_tenant_id (str):
        body (SourceSelectionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SourceSelectionPreview
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_tenant_id=x_tenant_id,
        )
    ).parsed
