from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.account_deletion_receipt import AccountDeletionReceipt
from ...models.account_deletion_status_proof import AccountDeletionStatusProof
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    *,
    body: AccountDeletionStatusProof,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/account/deletion-requests/status",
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
    *,
    client: AuthenticatedClient | Client,
    body: AccountDeletionStatusProof,
) -> Response[AccountDeletionReceipt | Error]:
    """Get the status of an account deletion

     Read only the lifecycle receipt identified by the exact status token. This proof grants no account,
    workspace or action authority. Works after account closure invalidates normal credentials. No
    account email, identity or company data is returned.

    Args:
        body (AccountDeletionStatusProof):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccountDeletionReceipt | Error]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: AccountDeletionStatusProof,
) -> AccountDeletionReceipt | Error | None:
    """Get the status of an account deletion

     Read only the lifecycle receipt identified by the exact status token. This proof grants no account,
    workspace or action authority. Works after account closure invalidates normal credentials. No
    account email, identity or company data is returned.

    Args:
        body (AccountDeletionStatusProof):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccountDeletionReceipt | Error
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AccountDeletionStatusProof,
) -> Response[AccountDeletionReceipt | Error]:
    """Get the status of an account deletion

     Read only the lifecycle receipt identified by the exact status token. This proof grants no account,
    workspace or action authority. Works after account closure invalidates normal credentials. No
    account email, identity or company data is returned.

    Args:
        body (AccountDeletionStatusProof):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccountDeletionReceipt | Error]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: AccountDeletionStatusProof,
) -> AccountDeletionReceipt | Error | None:
    """Get the status of an account deletion

     Read only the lifecycle receipt identified by the exact status token. This proof grants no account,
    workspace or action authority. Works after account closure invalidates normal credentials. No
    account email, identity or company data is returned.

    Args:
        body (AccountDeletionStatusProof):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccountDeletionReceipt | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
