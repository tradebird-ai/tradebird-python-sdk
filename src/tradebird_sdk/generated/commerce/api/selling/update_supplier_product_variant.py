from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.selling_product_variant import SellingProductVariant
from ...models.update_selling_product_variant_request import UpdateSellingProductVariantRequest
from ...types import Response


def _get_kwargs(
    variant_id: UUID,
    *,
    body: UpdateSellingProductVariantRequest,
    idempotency_key: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v1/workspace/supplier/product-variants/{variant_id}".format(
            variant_id=quote(str(variant_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | SellingProductVariant | None:
    if response.status_code == 200:
        response_200 = SellingProductVariant.from_dict(response.json())

        return response_200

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
    variant_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateSellingProductVariantRequest,
    idempotency_key: str,
) -> Response[Error | SellingProductVariant]:
    """Update a supplier product variant

     Requires supplier:read for reads, or supplier:write and current company administrator authority for
    changes. Draft catalogue changes do not publish the supplier profile.

    Args:
        variant_id (UUID):
        idempotency_key (str):
        body (UpdateSellingProductVariantRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SellingProductVariant]
    """

    kwargs = _get_kwargs(
        variant_id=variant_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    variant_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateSellingProductVariantRequest,
    idempotency_key: str,
) -> Error | SellingProductVariant | None:
    """Update a supplier product variant

     Requires supplier:read for reads, or supplier:write and current company administrator authority for
    changes. Draft catalogue changes do not publish the supplier profile.

    Args:
        variant_id (UUID):
        idempotency_key (str):
        body (UpdateSellingProductVariantRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SellingProductVariant
    """

    return sync_detailed(
        variant_id=variant_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    variant_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateSellingProductVariantRequest,
    idempotency_key: str,
) -> Response[Error | SellingProductVariant]:
    """Update a supplier product variant

     Requires supplier:read for reads, or supplier:write and current company administrator authority for
    changes. Draft catalogue changes do not publish the supplier profile.

    Args:
        variant_id (UUID):
        idempotency_key (str):
        body (UpdateSellingProductVariantRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SellingProductVariant]
    """

    kwargs = _get_kwargs(
        variant_id=variant_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    variant_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateSellingProductVariantRequest,
    idempotency_key: str,
) -> Error | SellingProductVariant | None:
    """Update a supplier product variant

     Requires supplier:read for reads, or supplier:write and current company administrator authority for
    changes. Draft catalogue changes do not publish the supplier profile.

    Args:
        variant_id (UUID):
        idempotency_key (str):
        body (UpdateSellingProductVariantRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SellingProductVariant
    """

    return (
        await asyncio_detailed(
            variant_id=variant_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
