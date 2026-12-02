from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.operation_done import OperationDone
from ...types import Response


def _get_kwargs(
    id: UUID,
    supplier_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/api/v1/workspace/buying/{id}/suppliers/{supplier_id}".format(
            id=quote(str(id), safe=""),
            supplier_id=quote(str(supplier_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | OperationDone:
    if response.status_code == 200:
        response_200 = OperationDone.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | OperationDone]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    supplier_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | OperationDone]:
    """Remove a supplier from a buying space

    Args:
        id (UUID):
        supplier_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | OperationDone]
    """

    kwargs = _get_kwargs(
        id=id,
        supplier_id=supplier_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    supplier_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Error | OperationDone | None:
    """Remove a supplier from a buying space

    Args:
        id (UUID):
        supplier_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | OperationDone
    """

    return sync_detailed(
        id=id,
        supplier_id=supplier_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    supplier_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | OperationDone]:
    """Remove a supplier from a buying space

    Args:
        id (UUID):
        supplier_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | OperationDone]
    """

    kwargs = _get_kwargs(
        id=id,
        supplier_id=supplier_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    supplier_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Error | OperationDone | None:
    """Remove a supplier from a buying space

    Args:
        id (UUID):
        supplier_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | OperationDone
    """

    return (
        await asyncio_detailed(
            id=id,
            supplier_id=supplier_id,
            client=client,
        )
    ).parsed
