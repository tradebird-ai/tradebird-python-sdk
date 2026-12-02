from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.browser_list_connected_apps_visibility import BrowserListConnectedAppsVisibility
from ...models.connected_app_list import ConnectedAppList
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    visibility: BrowserListConnectedAppsVisibility | Unset = BrowserListConnectedAppsVisibility.OWN,
    before: UUID | Unset = UNSET,
    x_tenant_id: UUID,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Tenant-Id"] = x_tenant_id

    params: dict[str, Any] = {}

    json_visibility: str | Unset = UNSET
    if not isinstance(visibility, Unset):
        json_visibility = visibility.value

    params["visibility"] = json_visibility

    json_before: str | Unset = UNSET
    if not isinstance(before, Unset):
        json_before = str(before)
    params["before"] = json_before

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/settings/integrations/connected-apps",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ConnectedAppList | Error:
    if response.status_code == 200:
        response_200 = ConnectedAppList.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ConnectedAppList | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    visibility: BrowserListConnectedAppsVisibility | Unset = BrowserListConnectedAppsVisibility.OWN,
    before: UUID | Unset = UNSET,
    x_tenant_id: UUID,
) -> Response[ConnectedAppList | Error]:
    """
    Args:
        visibility (BrowserListConnectedAppsVisibility | Unset):  Default:
            BrowserListConnectedAppsVisibility.OWN.
        before (UUID | Unset):
        x_tenant_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConnectedAppList | Error]
    """

    kwargs = _get_kwargs(
        visibility=visibility,
        before=before,
        x_tenant_id=x_tenant_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    visibility: BrowserListConnectedAppsVisibility | Unset = BrowserListConnectedAppsVisibility.OWN,
    before: UUID | Unset = UNSET,
    x_tenant_id: UUID,
) -> ConnectedAppList | Error | None:
    """
    Args:
        visibility (BrowserListConnectedAppsVisibility | Unset):  Default:
            BrowserListConnectedAppsVisibility.OWN.
        before (UUID | Unset):
        x_tenant_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConnectedAppList | Error
    """

    return sync_detailed(
        client=client,
        visibility=visibility,
        before=before,
        x_tenant_id=x_tenant_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    visibility: BrowserListConnectedAppsVisibility | Unset = BrowserListConnectedAppsVisibility.OWN,
    before: UUID | Unset = UNSET,
    x_tenant_id: UUID,
) -> Response[ConnectedAppList | Error]:
    """
    Args:
        visibility (BrowserListConnectedAppsVisibility | Unset):  Default:
            BrowserListConnectedAppsVisibility.OWN.
        before (UUID | Unset):
        x_tenant_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConnectedAppList | Error]
    """

    kwargs = _get_kwargs(
        visibility=visibility,
        before=before,
        x_tenant_id=x_tenant_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    visibility: BrowserListConnectedAppsVisibility | Unset = BrowserListConnectedAppsVisibility.OWN,
    before: UUID | Unset = UNSET,
    x_tenant_id: UUID,
) -> ConnectedAppList | Error | None:
    """
    Args:
        visibility (BrowserListConnectedAppsVisibility | Unset):  Default:
            BrowserListConnectedAppsVisibility.OWN.
        before (UUID | Unset):
        x_tenant_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConnectedAppList | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            visibility=visibility,
            before=before,
            x_tenant_id=x_tenant_id,
        )
    ).parsed
