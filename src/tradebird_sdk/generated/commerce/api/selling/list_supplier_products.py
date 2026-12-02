from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_supplier_products_response_200 import ListSupplierProductsResponse200
from ...models.list_supplier_products_status import ListSupplierProductsStatus
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    limit: int | Unset = 20,
    starting_after: str | Unset = UNSET,
    query: str | Unset = UNSET,
    status: ListSupplierProductsStatus | Unset = UNSET,
    category: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["starting_after"] = starting_after

    params["query"] = query

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status.value

    params["status"] = json_status

    params["category"] = category

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspace/supplier/products",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | ListSupplierProductsResponse200 | None:
    if response.status_code == 200:
        response_200 = ListSupplierProductsResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | ListSupplierProductsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 20,
    starting_after: str | Unset = UNSET,
    query: str | Unset = UNSET,
    status: ListSupplierProductsStatus | Unset = UNSET,
    category: str | Unset = UNSET,
) -> Response[Error | ListSupplierProductsResponse200]:
    """List supplier products

     Requires supplier:read for reads, or supplier:write and current company administrator authority for
    changes. Draft catalogue changes do not publish the supplier profile.

    Args:
        limit (int | Unset):  Default: 20.
        starting_after (str | Unset):
        query (str | Unset):
        status (ListSupplierProductsStatus | Unset):
        category (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListSupplierProductsResponse200]
    """

    kwargs = _get_kwargs(
        limit=limit,
        starting_after=starting_after,
        query=query,
        status=status,
        category=category,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 20,
    starting_after: str | Unset = UNSET,
    query: str | Unset = UNSET,
    status: ListSupplierProductsStatus | Unset = UNSET,
    category: str | Unset = UNSET,
) -> Error | ListSupplierProductsResponse200 | None:
    """List supplier products

     Requires supplier:read for reads, or supplier:write and current company administrator authority for
    changes. Draft catalogue changes do not publish the supplier profile.

    Args:
        limit (int | Unset):  Default: 20.
        starting_after (str | Unset):
        query (str | Unset):
        status (ListSupplierProductsStatus | Unset):
        category (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListSupplierProductsResponse200
    """

    return sync_detailed(
        client=client,
        limit=limit,
        starting_after=starting_after,
        query=query,
        status=status,
        category=category,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 20,
    starting_after: str | Unset = UNSET,
    query: str | Unset = UNSET,
    status: ListSupplierProductsStatus | Unset = UNSET,
    category: str | Unset = UNSET,
) -> Response[Error | ListSupplierProductsResponse200]:
    """List supplier products

     Requires supplier:read for reads, or supplier:write and current company administrator authority for
    changes. Draft catalogue changes do not publish the supplier profile.

    Args:
        limit (int | Unset):  Default: 20.
        starting_after (str | Unset):
        query (str | Unset):
        status (ListSupplierProductsStatus | Unset):
        category (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListSupplierProductsResponse200]
    """

    kwargs = _get_kwargs(
        limit=limit,
        starting_after=starting_after,
        query=query,
        status=status,
        category=category,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 20,
    starting_after: str | Unset = UNSET,
    query: str | Unset = UNSET,
    status: ListSupplierProductsStatus | Unset = UNSET,
    category: str | Unset = UNSET,
) -> Error | ListSupplierProductsResponse200 | None:
    """List supplier products

     Requires supplier:read for reads, or supplier:write and current company administrator authority for
    changes. Draft catalogue changes do not publish the supplier profile.

    Args:
        limit (int | Unset):  Default: 20.
        starting_after (str | Unset):
        query (str | Unset):
        status (ListSupplierProductsStatus | Unset):
        category (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListSupplierProductsResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            limit=limit,
            starting_after=starting_after,
            query=query,
            status=status,
            category=category,
        )
    ).parsed
