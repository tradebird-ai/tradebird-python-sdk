from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_supplier_connections_side import ListSupplierConnectionsSide
from ...models.list_supplier_connections_status import ListSupplierConnectionsStatus
from ...models.supplier_connection_page import SupplierConnectionPage
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    before: UUID | Unset = UNSET,
    limit: int | Unset = 50,
    side: ListSupplierConnectionsSide | Unset = UNSET,
    status: ListSupplierConnectionsStatus | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_before: str | Unset = UNSET
    if not isinstance(before, Unset):
        json_before = str(before)
    params["before"] = json_before

    params["limit"] = limit

    json_side: str | Unset = UNSET
    if not isinstance(side, Unset):
        json_side = side.value

    params["side"] = json_side

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status.value

    params["status"] = json_status

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspace/supplier-connections",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | SupplierConnectionPage:
    if response.status_code == 200:
        response_200 = SupplierConnectionPage.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | SupplierConnectionPage]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    before: UUID | Unset = UNSET,
    limit: int | Unset = 50,
    side: ListSupplierConnectionsSide | Unset = UNSET,
    status: ListSupplierConnectionsStatus | Unset = UNSET,
) -> Response[Error | SupplierConnectionPage]:
    """List supplier connections

     List the current company's supplier relationships. Requires conversations:read. Only this company's
    private context is projected; relationship access grants no private Trade Session history.

    Args:
        before (UUID | Unset):
        limit (int | Unset):  Default: 50.
        side (ListSupplierConnectionsSide | Unset):
        status (ListSupplierConnectionsStatus | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SupplierConnectionPage]
    """

    kwargs = _get_kwargs(
        before=before,
        limit=limit,
        side=side,
        status=status,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    before: UUID | Unset = UNSET,
    limit: int | Unset = 50,
    side: ListSupplierConnectionsSide | Unset = UNSET,
    status: ListSupplierConnectionsStatus | Unset = UNSET,
) -> Error | SupplierConnectionPage | None:
    """List supplier connections

     List the current company's supplier relationships. Requires conversations:read. Only this company's
    private context is projected; relationship access grants no private Trade Session history.

    Args:
        before (UUID | Unset):
        limit (int | Unset):  Default: 50.
        side (ListSupplierConnectionsSide | Unset):
        status (ListSupplierConnectionsStatus | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SupplierConnectionPage
    """

    return sync_detailed(
        client=client,
        before=before,
        limit=limit,
        side=side,
        status=status,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    before: UUID | Unset = UNSET,
    limit: int | Unset = 50,
    side: ListSupplierConnectionsSide | Unset = UNSET,
    status: ListSupplierConnectionsStatus | Unset = UNSET,
) -> Response[Error | SupplierConnectionPage]:
    """List supplier connections

     List the current company's supplier relationships. Requires conversations:read. Only this company's
    private context is projected; relationship access grants no private Trade Session history.

    Args:
        before (UUID | Unset):
        limit (int | Unset):  Default: 50.
        side (ListSupplierConnectionsSide | Unset):
        status (ListSupplierConnectionsStatus | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SupplierConnectionPage]
    """

    kwargs = _get_kwargs(
        before=before,
        limit=limit,
        side=side,
        status=status,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    before: UUID | Unset = UNSET,
    limit: int | Unset = 50,
    side: ListSupplierConnectionsSide | Unset = UNSET,
    status: ListSupplierConnectionsStatus | Unset = UNSET,
) -> Error | SupplierConnectionPage | None:
    """List supplier connections

     List the current company's supplier relationships. Requires conversations:read. Only this company's
    private context is projected; relationship access grants no private Trade Session history.

    Args:
        before (UUID | Unset):
        limit (int | Unset):  Default: 50.
        side (ListSupplierConnectionsSide | Unset):
        status (ListSupplierConnectionsStatus | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SupplierConnectionPage
    """

    return (
        await asyncio_detailed(
            client=client,
            before=before,
            limit=limit,
            side=side,
            status=status,
        )
    ).parsed
