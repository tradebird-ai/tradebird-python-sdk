from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.account_deletion_confirmation import AccountDeletionConfirmation
from ...models.account_deletion_receipt import AccountDeletionReceipt
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    id: UUID,
    *,
    body: AccountDeletionConfirmation,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/settings/account-deletion-requests/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AccountDeletionReceipt | Error:
    if response.status_code == 200:
        response_200 = AccountDeletionReceipt.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AccountDeletionReceipt | Error]:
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
    body: AccountDeletionConfirmation,
) -> Response[AccountDeletionReceipt | Error]:
    """Browser-only human account closure. Requires owning signed-in identity, same origin, exact DELETE
    confirmation and the still-authorized unexpired request. Shared-workspace ownership must be
    transferred first.

    Args:
        id (UUID):
        body (AccountDeletionConfirmation):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccountDeletionReceipt | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: AccountDeletionConfirmation,
) -> AccountDeletionReceipt | Error | None:
    """Browser-only human account closure. Requires owning signed-in identity, same origin, exact DELETE
    confirmation and the still-authorized unexpired request. Shared-workspace ownership must be
    transferred first.

    Args:
        id (UUID):
        body (AccountDeletionConfirmation):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccountDeletionReceipt | Error
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: AccountDeletionConfirmation,
) -> Response[AccountDeletionReceipt | Error]:
    """Browser-only human account closure. Requires owning signed-in identity, same origin, exact DELETE
    confirmation and the still-authorized unexpired request. Shared-workspace ownership must be
    transferred first.

    Args:
        id (UUID):
        body (AccountDeletionConfirmation):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccountDeletionReceipt | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: AccountDeletionConfirmation,
) -> AccountDeletionReceipt | Error | None:
    """Browser-only human account closure. Requires owning signed-in identity, same origin, exact DELETE
    confirmation and the still-authorized unexpired request. Shared-workspace ownership must be
    transferred first.

    Args:
        id (UUID):
        body (AccountDeletionConfirmation):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccountDeletionReceipt | Error
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
