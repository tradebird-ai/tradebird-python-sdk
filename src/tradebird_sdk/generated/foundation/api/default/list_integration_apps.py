from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.integration_app_list import IntegrationAppList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    connector: str | Unset = UNSET,
    q: str | Unset = UNSET,
    after: str | Unset = UNSET,
    x_tenant_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Tenant-Id"] = x_tenant_id

    params: dict[str, Any] = {}

    params["connector"] = connector

    params["q"] = q

    params["after"] = after

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspace/integration-apps",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | IntegrationAppList:
    if response.status_code == 200:
        response_200 = IntegrationAppList.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | IntegrationAppList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    connector: str | Unset = UNSET,
    q: str | Unset = UNSET,
    after: str | Unset = UNSET,
    x_tenant_id: str,
) -> Response[Error | IntegrationAppList]:
    """List apps you can connect

    Args:
        connector (str | Unset):
        q (str | Unset):
        after (str | Unset):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | IntegrationAppList]
    """

    kwargs = _get_kwargs(
        connector=connector,
        q=q,
        after=after,
        x_tenant_id=x_tenant_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    connector: str | Unset = UNSET,
    q: str | Unset = UNSET,
    after: str | Unset = UNSET,
    x_tenant_id: str,
) -> Error | IntegrationAppList | None:
    """List apps you can connect

    Args:
        connector (str | Unset):
        q (str | Unset):
        after (str | Unset):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | IntegrationAppList
    """

    return sync_detailed(
        client=client,
        connector=connector,
        q=q,
        after=after,
        x_tenant_id=x_tenant_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    connector: str | Unset = UNSET,
    q: str | Unset = UNSET,
    after: str | Unset = UNSET,
    x_tenant_id: str,
) -> Response[Error | IntegrationAppList]:
    """List apps you can connect

    Args:
        connector (str | Unset):
        q (str | Unset):
        after (str | Unset):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | IntegrationAppList]
    """

    kwargs = _get_kwargs(
        connector=connector,
        q=q,
        after=after,
        x_tenant_id=x_tenant_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    connector: str | Unset = UNSET,
    q: str | Unset = UNSET,
    after: str | Unset = UNSET,
    x_tenant_id: str,
) -> Error | IntegrationAppList | None:
    """List apps you can connect

    Args:
        connector (str | Unset):
        q (str | Unset):
        after (str | Unset):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | IntegrationAppList
    """

    return (
        await asyncio_detailed(
            client=client,
            connector=connector,
            q=q,
            after=after,
            x_tenant_id=x_tenant_id,
        )
    ).parsed
