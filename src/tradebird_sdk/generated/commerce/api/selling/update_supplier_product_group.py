from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.seller_product_group import SellerProductGroup
from ...models.update_seller_product_group_request import UpdateSellerProductGroupRequest
from ...types import Response


def _get_kwargs(
    product_group_id: UUID,
    *,
    body: UpdateSellerProductGroupRequest,
    idempotency_key: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v1/workspace/supplier/product-groups/{product_group_id}".format(
            product_group_id=quote(str(product_group_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | SellerProductGroup | None:
    if response.status_code == 200:
        response_200 = SellerProductGroup.from_dict(response.json())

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
) -> Response[Error | SellerProductGroup]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    product_group_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateSellerProductGroupRequest,
    idempotency_key: str,
) -> Response[Error | SellerProductGroup]:
    """Update a supplier product group

     Requires supplier:read for reads, or supplier:write and current company administrator authority for
    changes. Draft catalogue changes do not publish the supplier profile.

    Args:
        product_group_id (UUID):
        idempotency_key (str):
        body (UpdateSellerProductGroupRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SellerProductGroup]
    """

    kwargs = _get_kwargs(
        product_group_id=product_group_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    product_group_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateSellerProductGroupRequest,
    idempotency_key: str,
) -> Error | SellerProductGroup | None:
    """Update a supplier product group

     Requires supplier:read for reads, or supplier:write and current company administrator authority for
    changes. Draft catalogue changes do not publish the supplier profile.

    Args:
        product_group_id (UUID):
        idempotency_key (str):
        body (UpdateSellerProductGroupRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SellerProductGroup
    """

    return sync_detailed(
        product_group_id=product_group_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    product_group_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateSellerProductGroupRequest,
    idempotency_key: str,
) -> Response[Error | SellerProductGroup]:
    """Update a supplier product group

     Requires supplier:read for reads, or supplier:write and current company administrator authority for
    changes. Draft catalogue changes do not publish the supplier profile.

    Args:
        product_group_id (UUID):
        idempotency_key (str):
        body (UpdateSellerProductGroupRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SellerProductGroup]
    """

    kwargs = _get_kwargs(
        product_group_id=product_group_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    product_group_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateSellerProductGroupRequest,
    idempotency_key: str,
) -> Error | SellerProductGroup | None:
    """Update a supplier product group

     Requires supplier:read for reads, or supplier:write and current company administrator authority for
    changes. Draft catalogue changes do not publish the supplier profile.

    Args:
        product_group_id (UUID):
        idempotency_key (str):
        body (UpdateSellerProductGroupRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SellerProductGroup
    """

    return (
        await asyncio_detailed(
            product_group_id=product_group_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
