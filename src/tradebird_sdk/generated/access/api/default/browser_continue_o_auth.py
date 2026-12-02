from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.o_auth_continuation import OAuthContinuation
from ...models.o_auth_continuation_result import OAuthContinuationResult
from ...types import Response


def _get_kwargs(
    *,
    body: OAuthContinuation,
    x_tenant_id: UUID,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Tenant-Id"] = x_tenant_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/settings/integrations/oauth/continue",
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
    body: OAuthContinuation,
    x_tenant_id: UUID,
) -> Response[Error | OAuthContinuationResult]:
    """Browser-only explicit approval of Tradebird permissions for one company, followed by provider
    authorization. Current membership and each selected permission are checked. This preparation is not
    an active grant; only verified provider consent can activate it.

    Args:
        x_tenant_id (UUID):
        body (OAuthContinuation):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | OAuthContinuationResult]
    """

    kwargs = _get_kwargs(
        body=body,
        x_tenant_id=x_tenant_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: OAuthContinuation,
    x_tenant_id: UUID,
) -> Error | OAuthContinuationResult | None:
    """Browser-only explicit approval of Tradebird permissions for one company, followed by provider
    authorization. Current membership and each selected permission are checked. This preparation is not
    an active grant; only verified provider consent can activate it.

    Args:
        x_tenant_id (UUID):
        body (OAuthContinuation):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | OAuthContinuationResult
    """

    return sync_detailed(
        client=client,
        body=body,
        x_tenant_id=x_tenant_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: OAuthContinuation,
    x_tenant_id: UUID,
) -> Response[Error | OAuthContinuationResult]:
    """Browser-only explicit approval of Tradebird permissions for one company, followed by provider
    authorization. Current membership and each selected permission are checked. This preparation is not
    an active grant; only verified provider consent can activate it.

    Args:
        x_tenant_id (UUID):
        body (OAuthContinuation):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | OAuthContinuationResult]
    """

    kwargs = _get_kwargs(
        body=body,
        x_tenant_id=x_tenant_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: OAuthContinuation,
    x_tenant_id: UUID,
) -> Error | OAuthContinuationResult | None:
    """Browser-only explicit approval of Tradebird permissions for one company, followed by provider
    authorization. Current membership and each selected permission are checked. This preparation is not
    an active grant; only verified provider consent can activate it.

    Args:
        x_tenant_id (UUID):
        body (OAuthContinuation):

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
            x_tenant_id=x_tenant_id,
        )
    ).parsed
