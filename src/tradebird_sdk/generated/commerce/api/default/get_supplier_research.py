from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.supplier_research import SupplierResearch
from ...types import Response


def _get_kwargs(
    id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspace/supplier/research/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | SupplierResearch:
    if response.status_code == 200:
        response_200 = SupplierResearch.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | SupplierResearch]:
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
) -> Response[Error | SupplierResearch]:
    """Get supplier profile research results

     Use the research ID returned by [Start supplier profile
    research](#tag/selling/POST/workspace/supplier/research) or [List supplier profile
    research](#tag/selling/GET/workspace/supplier/research). Review completed research before applying
    any of it.

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SupplierResearch]
    """

    kwargs = _get_kwargs(
        id=id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Error | SupplierResearch | None:
    """Get supplier profile research results

     Use the research ID returned by [Start supplier profile
    research](#tag/selling/POST/workspace/supplier/research) or [List supplier profile
    research](#tag/selling/GET/workspace/supplier/research). Review completed research before applying
    any of it.

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SupplierResearch
    """

    return sync_detailed(
        id=id,
        client=client,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | SupplierResearch]:
    """Get supplier profile research results

     Use the research ID returned by [Start supplier profile
    research](#tag/selling/POST/workspace/supplier/research) or [List supplier profile
    research](#tag/selling/GET/workspace/supplier/research). Review completed research before applying
    any of it.

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SupplierResearch]
    """

    kwargs = _get_kwargs(
        id=id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Error | SupplierResearch | None:
    """Get supplier profile research results

     Use the research ID returned by [Start supplier profile
    research](#tag/selling/POST/workspace/supplier/research) or [List supplier profile
    research](#tag/selling/GET/workspace/supplier/research). Review completed research before applying
    any of it.

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SupplierResearch
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
        )
    ).parsed
