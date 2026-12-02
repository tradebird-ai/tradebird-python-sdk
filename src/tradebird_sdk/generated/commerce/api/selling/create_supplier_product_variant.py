from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_selling_product_variant_request import CreateSellingProductVariantRequest
from ...models.error import Error
from ...models.selling_product_variant import SellingProductVariant
from ...types import Response


def _get_kwargs(
    selling_product_id: UUID,
    *,
    body: CreateSellingProductVariantRequest,
    idempotency_key: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/supplier/products/{selling_product_id}/variants".format(
            selling_product_id=quote(str(selling_product_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | SellingProductVariant | None:
    if response.status_code == 201:
        response_201 = SellingProductVariant.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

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
) -> Response[Error | SellingProductVariant]:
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
    body: CreateSellingProductVariantRequest,
    idempotency_key: str,
) -> Response[Error | SellingProductVariant]:
    """Create a variant of a supplier product

     Requires supplier:read for reads, or supplier:write and current company administrator authority for
    changes. Draft catalogue changes do not publish the supplier profile.

    Args:
        selling_product_id (UUID):
        idempotency_key (str):
        body (CreateSellingProductVariantRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SellingProductVariant]
    """

    kwargs = _get_kwargs(
        selling_product_id=selling_product_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    selling_product_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: CreateSellingProductVariantRequest,
    idempotency_key: str,
) -> Error | SellingProductVariant | None:
    """Create a variant of a supplier product

     Requires supplier:read for reads, or supplier:write and current company administrator authority for
    changes. Draft catalogue changes do not publish the supplier profile.

    Args:
        selling_product_id (UUID):
        idempotency_key (str):
        body (CreateSellingProductVariantRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SellingProductVariant
    """

    return sync_detailed(
        selling_product_id=selling_product_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    selling_product_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: CreateSellingProductVariantRequest,
    idempotency_key: str,
) -> Response[Error | SellingProductVariant]:
    """Create a variant of a supplier product

     Requires supplier:read for reads, or supplier:write and current company administrator authority for
    changes. Draft catalogue changes do not publish the supplier profile.

    Args:
        selling_product_id (UUID):
        idempotency_key (str):
        body (CreateSellingProductVariantRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SellingProductVariant]
    """

    kwargs = _get_kwargs(
        selling_product_id=selling_product_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    selling_product_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: CreateSellingProductVariantRequest,
    idempotency_key: str,
) -> Error | SellingProductVariant | None:
    """Create a variant of a supplier product

     Requires supplier:read for reads, or supplier:write and current company administrator authority for
    changes. Draft catalogue changes do not publish the supplier profile.

    Args:
        selling_product_id (UUID):
        idempotency_key (str):
        body (CreateSellingProductVariantRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SellingProductVariant
    """

    return (
        await asyncio_detailed(
            selling_product_id=selling_product_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
