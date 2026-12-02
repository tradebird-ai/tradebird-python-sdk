from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.key_activity_list import KeyActivityList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: UUID,
    *,
    before: UUID | Unset = UNSET,
    x_tenant_id: UUID,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Tenant-Id"] = x_tenant_id

    params: dict[str, Any] = {}

    json_before: str | Unset = UNSET
    if not isinstance(before, Unset):
        json_before = str(before)
    params["before"] = json_before

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/settings/integrations/api-keys/{id}/activity".format(
            id=quote(str(id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | KeyActivityList:
    if response.status_code == 200:
        response_200 = KeyActivityList.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | KeyActivityList]:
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
    before: UUID | Unset = UNSET,
    x_tenant_id: UUID,
) -> Response[Error | KeyActivityList]:
    """Request metadata is available for 30 days; access changes for 365 days. Messages and secrets are
    excluded.

    Args:
        id (UUID):
        before (UUID | Unset):
        x_tenant_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | KeyActivityList]
    """

    kwargs = _get_kwargs(
        id=id,
        before=before,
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
    before: UUID | Unset = UNSET,
    x_tenant_id: UUID,
) -> Error | KeyActivityList | None:
    """Request metadata is available for 30 days; access changes for 365 days. Messages and secrets are
    excluded.

    Args:
        id (UUID):
        before (UUID | Unset):
        x_tenant_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | KeyActivityList
    """

    return sync_detailed(
        id=id,
        client=client,
        before=before,
        x_tenant_id=x_tenant_id,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    before: UUID | Unset = UNSET,
    x_tenant_id: UUID,
) -> Response[Error | KeyActivityList]:
    """Request metadata is available for 30 days; access changes for 365 days. Messages and secrets are
    excluded.

    Args:
        id (UUID):
        before (UUID | Unset):
        x_tenant_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | KeyActivityList]
    """

    kwargs = _get_kwargs(
        id=id,
        before=before,
        x_tenant_id=x_tenant_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    before: UUID | Unset = UNSET,
    x_tenant_id: UUID,
) -> Error | KeyActivityList | None:
    """Request metadata is available for 30 days; access changes for 365 days. Messages and secrets are
    excluded.

    Args:
        id (UUID):
        before (UUID | Unset):
        x_tenant_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | KeyActivityList
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            before=before,
            x_tenant_id=x_tenant_id,
        )
    ).parsed
