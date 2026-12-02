from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.buying_overview import BuyingOverview
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    id: UUID,
    overview_id: UUID,
    *,
    idempotency_key: str,
    x_tenant_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    headers["X-Tenant-Id"] = x_tenant_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/buying-spaces/{id}/overviews/{overview_id}/retry".format(
            id=quote(str(id), safe=""),
            overview_id=quote(str(overview_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> BuyingOverview | Error:
    if response.status_code == 200:
        response_200 = BuyingOverview.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[BuyingOverview | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    overview_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    idempotency_key: str,
    x_tenant_id: str,
) -> Response[BuyingOverview | Error]:
    """Retry a buying overview

     Use the buying space ID and overview ID from [List buying overview
    results](#tag/buying/GET/workspace/buying-spaces/{id}/overviews). Check the overview list after
    requesting the retry.

    Args:
        id (UUID):
        overview_id (UUID):
        idempotency_key (str):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BuyingOverview | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        overview_id=overview_id,
        idempotency_key=idempotency_key,
        x_tenant_id=x_tenant_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    overview_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    idempotency_key: str,
    x_tenant_id: str,
) -> BuyingOverview | Error | None:
    """Retry a buying overview

     Use the buying space ID and overview ID from [List buying overview
    results](#tag/buying/GET/workspace/buying-spaces/{id}/overviews). Check the overview list after
    requesting the retry.

    Args:
        id (UUID):
        overview_id (UUID):
        idempotency_key (str):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BuyingOverview | Error
    """

    return sync_detailed(
        id=id,
        overview_id=overview_id,
        client=client,
        idempotency_key=idempotency_key,
        x_tenant_id=x_tenant_id,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    overview_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    idempotency_key: str,
    x_tenant_id: str,
) -> Response[BuyingOverview | Error]:
    """Retry a buying overview

     Use the buying space ID and overview ID from [List buying overview
    results](#tag/buying/GET/workspace/buying-spaces/{id}/overviews). Check the overview list after
    requesting the retry.

    Args:
        id (UUID):
        overview_id (UUID):
        idempotency_key (str):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BuyingOverview | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        overview_id=overview_id,
        idempotency_key=idempotency_key,
        x_tenant_id=x_tenant_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    overview_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    idempotency_key: str,
    x_tenant_id: str,
) -> BuyingOverview | Error | None:
    """Retry a buying overview

     Use the buying space ID and overview ID from [List buying overview
    results](#tag/buying/GET/workspace/buying-spaces/{id}/overviews). Check the overview list after
    requesting the retry.

    Args:
        id (UUID):
        overview_id (UUID):
        idempotency_key (str):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BuyingOverview | Error
    """

    return (
        await asyncio_detailed(
            id=id,
            overview_id=overview_id,
            client=client,
            idempotency_key=idempotency_key,
            x_tenant_id=x_tenant_id,
        )
    ).parsed
