from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.account_o_auth_continuation import AccountOAuthContinuation
from ...models.error import Error
from ...models.o_auth_continuation_result import OAuthContinuationResult
from ...types import Response


def _get_kwargs(
    *,
    body: AccountOAuthContinuation,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/settings/integrations/account/continue",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | OAuthContinuationResult:
    if response.status_code == 200:
        response_200 = OAuthContinuationResult.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | OAuthContinuationResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AccountOAuthContinuation,
) -> Response[Error | OAuthContinuationResult]:
    """Browser-only consent to list and create companies. Requires authenticated identity, same origin and
    current legal acceptance; grants no company data access.

    Args:
        body (AccountOAuthContinuation):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | OAuthContinuationResult]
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
    body: AccountOAuthContinuation,
) -> Error | OAuthContinuationResult | None:
    """Browser-only consent to list and create companies. Requires authenticated identity, same origin and
    current legal acceptance; grants no company data access.

    Args:
        body (AccountOAuthContinuation):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | OAuthContinuationResult
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AccountOAuthContinuation,
) -> Response[Error | OAuthContinuationResult]:
    """Browser-only consent to list and create companies. Requires authenticated identity, same origin and
    current legal acceptance; grants no company data access.

    Args:
        body (AccountOAuthContinuation):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | OAuthContinuationResult]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: AccountOAuthContinuation,
) -> Error | OAuthContinuationResult | None:
    """Browser-only consent to list and create companies. Requires authenticated identity, same origin and
    current legal acceptance; grants no company data access.

    Args:
        body (AccountOAuthContinuation):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | OAuthContinuationResult
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
