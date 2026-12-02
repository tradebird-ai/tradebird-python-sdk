from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.buying_overview_list import BuyingOverviewList
from ...models.buying_overview_source_setting import BuyingOverviewSourceSetting
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    id: UUID,
    seller_id: UUID,
    *,
    body: BuyingOverviewSourceSetting,
    idempotency_key: str,
    x_tenant_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    headers["X-Tenant-Id"] = x_tenant_id

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/workspace/buying-spaces/{id}/overview-sources/{seller_id}".format(
            id=quote(str(id), safe=""),
            seller_id=quote(str(seller_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> BuyingOverviewList | Error:
    if response.status_code == 200:
        response_200 = BuyingOverviewList.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[BuyingOverviewList | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    seller_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: BuyingOverviewSourceSetting,
    idempotency_key: str,
    x_tenant_id: str,
) -> Response[BuyingOverviewList | Error]:
    """Choose a source for the buying overview

    Args:
        id (UUID):
        seller_id (UUID):
        idempotency_key (str):
        x_tenant_id (str):
        body (BuyingOverviewSourceSetting):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BuyingOverviewList | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        seller_id=seller_id,
        body=body,
        idempotency_key=idempotency_key,
        x_tenant_id=x_tenant_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    seller_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: BuyingOverviewSourceSetting,
    idempotency_key: str,
    x_tenant_id: str,
) -> BuyingOverviewList | Error | None:
    """Choose a source for the buying overview

    Args:
        id (UUID):
        seller_id (UUID):
        idempotency_key (str):
        x_tenant_id (str):
        body (BuyingOverviewSourceSetting):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BuyingOverviewList | Error
    """

    return sync_detailed(
        id=id,
        seller_id=seller_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
        x_tenant_id=x_tenant_id,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    seller_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: BuyingOverviewSourceSetting,
    idempotency_key: str,
    x_tenant_id: str,
) -> Response[BuyingOverviewList | Error]:
    """Choose a source for the buying overview

    Args:
        id (UUID):
        seller_id (UUID):
        idempotency_key (str):
        x_tenant_id (str):
        body (BuyingOverviewSourceSetting):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BuyingOverviewList | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        seller_id=seller_id,
        body=body,
        idempotency_key=idempotency_key,
        x_tenant_id=x_tenant_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    seller_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: BuyingOverviewSourceSetting,
    idempotency_key: str,
    x_tenant_id: str,
) -> BuyingOverviewList | Error | None:
    """Choose a source for the buying overview

    Args:
        id (UUID):
        seller_id (UUID):
        idempotency_key (str):
        x_tenant_id (str):
        body (BuyingOverviewSourceSetting):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BuyingOverviewList | Error
    """

    return (
        await asyncio_detailed(
            id=id,
            seller_id=seller_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            x_tenant_id=x_tenant_id,
        )
    ).parsed
