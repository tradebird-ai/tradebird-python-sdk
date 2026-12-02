from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.apply_supplier_research import ApplySupplierResearch
from ...models.error import Error
from ...models.seller_profile_workspace import SellerProfileWorkspace
from ...types import Response


def _get_kwargs(
    id: UUID,
    *,
    body: ApplySupplierResearch,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/supplier/research/{id}/apply".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | SellerProfileWorkspace:
    if response.status_code == 200:
        response_200 = SellerProfileWorkspace.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | SellerProfileWorkspace]:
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
    body: ApplySupplierResearch,
) -> Response[Error | SellerProfileWorkspace]:
    """Apply research to the supplier profile draft

     Apply the selected results to the private draft. Use [Preview supplier profile
    publication](#tag/selling/GET/workspace/supplier/profile/preview) and [Publish the reviewed supplier
    profile](#tag/selling/POST/workspace/supplier/profile/publish) for a separate publication.

    Args:
        id (UUID):
        body (ApplySupplierResearch):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SellerProfileWorkspace]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ApplySupplierResearch,
) -> Error | SellerProfileWorkspace | None:
    """Apply research to the supplier profile draft

     Apply the selected results to the private draft. Use [Preview supplier profile
    publication](#tag/selling/GET/workspace/supplier/profile/preview) and [Publish the reviewed supplier
    profile](#tag/selling/POST/workspace/supplier/profile/publish) for a separate publication.

    Args:
        id (UUID):
        body (ApplySupplierResearch):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SellerProfileWorkspace
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ApplySupplierResearch,
) -> Response[Error | SellerProfileWorkspace]:
    """Apply research to the supplier profile draft

     Apply the selected results to the private draft. Use [Preview supplier profile
    publication](#tag/selling/GET/workspace/supplier/profile/preview) and [Publish the reviewed supplier
    profile](#tag/selling/POST/workspace/supplier/profile/publish) for a separate publication.

    Args:
        id (UUID):
        body (ApplySupplierResearch):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SellerProfileWorkspace]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ApplySupplierResearch,
) -> Error | SellerProfileWorkspace | None:
    """Apply research to the supplier profile draft

     Apply the selected results to the private draft. Use [Preview supplier profile
    publication](#tag/selling/GET/workspace/supplier/profile/preview) and [Publish the reviewed supplier
    profile](#tag/selling/POST/workspace/supplier/profile/publish) for a separate publication.

    Args:
        id (UUID):
        body (ApplySupplierResearch):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SellerProfileWorkspace
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
