from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.account_deletion_preparation import AccountDeletionPreparation
from ...models.account_deletion_request import AccountDeletionRequest
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    *,
    body: AccountDeletionPreparation,
    idempotency_key: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/account/deletion-requests",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AccountDeletionRequest | Error:
    if response.status_code == 200:
        response_200 = AccountDeletionRequest.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AccountDeletionRequest | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AccountDeletionPreparation,
    idempotency_key: str,
) -> Response[AccountDeletionRequest | Error]:
    """Prepare an account deletion request

     Prepare an expiring account-deletion handoff. Requires a personal credential with account:write, or
    independent account consent. Company keys are forbidden. This does not delete anything. The intended
    person must sign in and type DELETE in the browser. Generate status_token securely and retain it
    locally for status after normal credentials stop working. Reuse the same request key and token after
    an uncertain response.

    Args:
        idempotency_key (str):
        body (AccountDeletionPreparation):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccountDeletionRequest | Error]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: AccountDeletionPreparation,
    idempotency_key: str,
) -> AccountDeletionRequest | Error | None:
    """Prepare an account deletion request

     Prepare an expiring account-deletion handoff. Requires a personal credential with account:write, or
    independent account consent. Company keys are forbidden. This does not delete anything. The intended
    person must sign in and type DELETE in the browser. Generate status_token securely and retain it
    locally for status after normal credentials stop working. Reuse the same request key and token after
    an uncertain response.

    Args:
        idempotency_key (str):
        body (AccountDeletionPreparation):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccountDeletionRequest | Error
    """

    return sync_detailed(
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AccountDeletionPreparation,
    idempotency_key: str,
) -> Response[AccountDeletionRequest | Error]:
    """Prepare an account deletion request

     Prepare an expiring account-deletion handoff. Requires a personal credential with account:write, or
    independent account consent. Company keys are forbidden. This does not delete anything. The intended
    person must sign in and type DELETE in the browser. Generate status_token securely and retain it
    locally for status after normal credentials stop working. Reuse the same request key and token after
    an uncertain response.

    Args:
        idempotency_key (str):
        body (AccountDeletionPreparation):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccountDeletionRequest | Error]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: AccountDeletionPreparation,
    idempotency_key: str,
) -> AccountDeletionRequest | Error | None:
    """Prepare an account deletion request

     Prepare an expiring account-deletion handoff. Requires a personal credential with account:write, or
    independent account consent. Company keys are forbidden. This does not delete anything. The intended
    person must sign in and type DELETE in the browser. Generate status_token securely and retain it
    locally for status after normal credentials stop working. Reuse the same request key and token after
    an uncertain response.

    Args:
        idempotency_key (str):
        body (AccountDeletionPreparation):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccountDeletionRequest | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
