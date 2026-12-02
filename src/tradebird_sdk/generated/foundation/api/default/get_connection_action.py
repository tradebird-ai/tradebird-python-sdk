from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.connection_action_definition import ConnectionActionDefinition
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: UUID,
    key: str,
    *,
    version: str | Unset = UNSET,
    x_tenant_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Tenant-Id"] = x_tenant_id

    params: dict[str, Any] = {}

    params["version"] = version

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspace/integration-connections/{id}/actions/{key}".format(
            id=quote(str(id), safe=""),
            key=quote(str(key), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ConnectionActionDefinition | Error:
    if response.status_code == 200:
        response_200 = ConnectionActionDefinition.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ConnectionActionDefinition | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    key: str,
    *,
    client: AuthenticatedClient | Client,
    version: str | Unset = UNSET,
    x_tenant_id: str,
) -> Response[ConnectionActionDefinition | Error]:
    """Get a connection action definition

    Args:
        id (UUID):
        key (str):
        version (str | Unset):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConnectionActionDefinition | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        key=key,
        version=version,
        x_tenant_id=x_tenant_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    key: str,
    *,
    client: AuthenticatedClient | Client,
    version: str | Unset = UNSET,
    x_tenant_id: str,
) -> ConnectionActionDefinition | Error | None:
    """Get a connection action definition

    Args:
        id (UUID):
        key (str):
        version (str | Unset):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConnectionActionDefinition | Error
    """

    return sync_detailed(
        id=id,
        key=key,
        client=client,
        version=version,
        x_tenant_id=x_tenant_id,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    key: str,
    *,
    client: AuthenticatedClient | Client,
    version: str | Unset = UNSET,
    x_tenant_id: str,
) -> Response[ConnectionActionDefinition | Error]:
    """Get a connection action definition

    Args:
        id (UUID):
        key (str):
        version (str | Unset):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConnectionActionDefinition | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        key=key,
        version=version,
        x_tenant_id=x_tenant_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    key: str,
    *,
    client: AuthenticatedClient | Client,
    version: str | Unset = UNSET,
    x_tenant_id: str,
) -> ConnectionActionDefinition | Error | None:
    """Get a connection action definition

    Args:
        id (UUID):
        key (str):
        version (str | Unset):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConnectionActionDefinition | Error
    """

    return (
        await asyncio_detailed(
            id=id,
            key=key,
            client=client,
            version=version,
            x_tenant_id=x_tenant_id,
        )
    ).parsed
