from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.get_supplier_website_package_locale import GetSupplierWebsitePackageLocale
from ...models.get_supplier_website_package_theme import GetSupplierWebsitePackageTheme
from ...models.supplier_website_corners import SupplierWebsiteCorners
from ...models.supplier_website_mode import SupplierWebsiteMode
from ...models.supplier_website_package import SupplierWebsitePackage
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    locale: GetSupplierWebsitePackageLocale | Unset = GetSupplierWebsitePackageLocale.EN,
    theme: GetSupplierWebsitePackageTheme | Unset = GetSupplierWebsitePackageTheme.LIGHT,
    mode: SupplierWebsiteMode | Unset = UNSET,
    accent_color: str | Unset = UNSET,
    corners: SupplierWebsiteCorners | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_locale: str | Unset = UNSET
    if not isinstance(locale, Unset):
        json_locale = locale.value

    params["locale"] = json_locale

    json_theme: str | Unset = UNSET
    if not isinstance(theme, Unset):
        json_theme = theme.value

    params["theme"] = json_theme

    json_mode: str | Unset = UNSET
    if not isinstance(mode, Unset):
        json_mode = mode.value

    params["mode"] = json_mode

    params["accent_color"] = accent_color

    json_corners: str | Unset = UNSET
    if not isinstance(corners, Unset):
        json_corners = corners.value

    params["corners"] = json_corners

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspace/supplier/website/package",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | SupplierWebsitePackage | None:
    if response.status_code == 200:
        response_200 = SupplierWebsitePackage.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | SupplierWebsitePackage]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    locale: GetSupplierWebsitePackageLocale | Unset = GetSupplierWebsitePackageLocale.EN,
    theme: GetSupplierWebsitePackageTheme | Unset = GetSupplierWebsitePackageTheme.LIGHT,
    mode: SupplierWebsiteMode | Unset = UNSET,
    accent_color: str | Unset = UNSET,
    corners: SupplierWebsiteCorners | Unset = UNSET,
) -> Response[Error | SupplierWebsitePackage]:
    """Get the published supplier website package

     Requires supplier:read and current company administration. Generates install code in agent_discovery
    or contact_invitation mode, with supplier styling. Choices are encoded in the output, not saved
    configuration. Omitted mode preserves contact_invitation. Public facts only; never installs,
    publishes, changes agent availability or sends an inquiry.

    Args:
        locale (GetSupplierWebsitePackageLocale | Unset):  Default:
            GetSupplierWebsitePackageLocale.EN.
        theme (GetSupplierWebsitePackageTheme | Unset):  Default:
            GetSupplierWebsitePackageTheme.LIGHT.
        mode (SupplierWebsiteMode | Unset): Install-code presentation only. Does not publish,
            disable the agent, install anything or grant inquiry authority.
        accent_color (str | Unset):
        corners (SupplierWebsiteCorners | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SupplierWebsitePackage]
    """

    kwargs = _get_kwargs(
        locale=locale,
        theme=theme,
        mode=mode,
        accent_color=accent_color,
        corners=corners,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    locale: GetSupplierWebsitePackageLocale | Unset = GetSupplierWebsitePackageLocale.EN,
    theme: GetSupplierWebsitePackageTheme | Unset = GetSupplierWebsitePackageTheme.LIGHT,
    mode: SupplierWebsiteMode | Unset = UNSET,
    accent_color: str | Unset = UNSET,
    corners: SupplierWebsiteCorners | Unset = UNSET,
) -> Error | SupplierWebsitePackage | None:
    """Get the published supplier website package

     Requires supplier:read and current company administration. Generates install code in agent_discovery
    or contact_invitation mode, with supplier styling. Choices are encoded in the output, not saved
    configuration. Omitted mode preserves contact_invitation. Public facts only; never installs,
    publishes, changes agent availability or sends an inquiry.

    Args:
        locale (GetSupplierWebsitePackageLocale | Unset):  Default:
            GetSupplierWebsitePackageLocale.EN.
        theme (GetSupplierWebsitePackageTheme | Unset):  Default:
            GetSupplierWebsitePackageTheme.LIGHT.
        mode (SupplierWebsiteMode | Unset): Install-code presentation only. Does not publish,
            disable the agent, install anything or grant inquiry authority.
        accent_color (str | Unset):
        corners (SupplierWebsiteCorners | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SupplierWebsitePackage
    """

    return sync_detailed(
        client=client,
        locale=locale,
        theme=theme,
        mode=mode,
        accent_color=accent_color,
        corners=corners,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    locale: GetSupplierWebsitePackageLocale | Unset = GetSupplierWebsitePackageLocale.EN,
    theme: GetSupplierWebsitePackageTheme | Unset = GetSupplierWebsitePackageTheme.LIGHT,
    mode: SupplierWebsiteMode | Unset = UNSET,
    accent_color: str | Unset = UNSET,
    corners: SupplierWebsiteCorners | Unset = UNSET,
) -> Response[Error | SupplierWebsitePackage]:
    """Get the published supplier website package

     Requires supplier:read and current company administration. Generates install code in agent_discovery
    or contact_invitation mode, with supplier styling. Choices are encoded in the output, not saved
    configuration. Omitted mode preserves contact_invitation. Public facts only; never installs,
    publishes, changes agent availability or sends an inquiry.

    Args:
        locale (GetSupplierWebsitePackageLocale | Unset):  Default:
            GetSupplierWebsitePackageLocale.EN.
        theme (GetSupplierWebsitePackageTheme | Unset):  Default:
            GetSupplierWebsitePackageTheme.LIGHT.
        mode (SupplierWebsiteMode | Unset): Install-code presentation only. Does not publish,
            disable the agent, install anything or grant inquiry authority.
        accent_color (str | Unset):
        corners (SupplierWebsiteCorners | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SupplierWebsitePackage]
    """

    kwargs = _get_kwargs(
        locale=locale,
        theme=theme,
        mode=mode,
        accent_color=accent_color,
        corners=corners,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    locale: GetSupplierWebsitePackageLocale | Unset = GetSupplierWebsitePackageLocale.EN,
    theme: GetSupplierWebsitePackageTheme | Unset = GetSupplierWebsitePackageTheme.LIGHT,
    mode: SupplierWebsiteMode | Unset = UNSET,
    accent_color: str | Unset = UNSET,
    corners: SupplierWebsiteCorners | Unset = UNSET,
) -> Error | SupplierWebsitePackage | None:
    """Get the published supplier website package

     Requires supplier:read and current company administration. Generates install code in agent_discovery
    or contact_invitation mode, with supplier styling. Choices are encoded in the output, not saved
    configuration. Omitted mode preserves contact_invitation. Public facts only; never installs,
    publishes, changes agent availability or sends an inquiry.

    Args:
        locale (GetSupplierWebsitePackageLocale | Unset):  Default:
            GetSupplierWebsitePackageLocale.EN.
        theme (GetSupplierWebsitePackageTheme | Unset):  Default:
            GetSupplierWebsitePackageTheme.LIGHT.
        mode (SupplierWebsiteMode | Unset): Install-code presentation only. Does not publish,
            disable the agent, install anything or grant inquiry authority.
        accent_color (str | Unset):
        corners (SupplierWebsiteCorners | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SupplierWebsitePackage
    """

    return (
        await asyncio_detailed(
            client=client,
            locale=locale,
            theme=theme,
            mode=mode,
            accent_color=accent_color,
            corners=corners,
        )
    ).parsed
