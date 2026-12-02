from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_supplier_product_variants_response_200 import (
    ListSupplierProductVariantsResponse200,
)
from ...types import Response


def _get_kwargs(
    selling_product_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspace/supplier/products/{selling_product_id}/variants".format(
            selling_product_id=quote(str(selling_product_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | ListSupplierProductVariantsResponse200 | None:
    if response.status_code == 200:
        response_200 = ListSupplierProductVariantsResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | ListSupplierProductVariantsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    selling_product_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | ListSupplierProductVariantsResponse200]:
    """List variants of a supplier product

     Requires supplier:read for reads, or supplier:write and current company administrator authority for
    changes. Draft catalogue changes do not publish the supplier profile.

    Args:
        selling_product_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListSupplierProductVariantsResponse200]
    """

    kwargs = _get_kwargs(
        selling_product_id=selling_product_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    selling_product_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Error | ListSupplierProductVariantsResponse200 | None:
    """List variants of a supplier product

     Requires supplier:read for reads, or supplier:write and current company administrator authority for
    changes. Draft catalogue changes do not publish the supplier profile.

    Args:
        selling_product_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListSupplierProductVariantsResponse200
    """

    return sync_detailed(
        selling_product_id=selling_product_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    selling_product_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | ListSupplierProductVariantsResponse200]:
    """List variants of a supplier product

     Requires supplier:read for reads, or supplier:write and current company administrator authority for
    changes. Draft catalogue changes do not publish the supplier profile.

    Args:
        selling_product_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListSupplierProductVariantsResponse200]
    """

    kwargs = _get_kwargs(
        selling_product_id=selling_product_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    selling_product_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Error | ListSupplierProductVariantsResponse200 | None:
    """List variants of a supplier product

     Requires supplier:read for reads, or supplier:write and current company administrator authority for
    changes. Draft catalogue changes do not publish the supplier profile.

    Args:
        selling_product_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListSupplierProductVariantsResponse200
    """

    return (
        await asyncio_detailed(
            selling_product_id=selling_product_id,
            client=client,
        )
    ).parsed
