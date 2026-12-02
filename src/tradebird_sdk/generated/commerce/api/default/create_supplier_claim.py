from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.marketplace_company_claim_create_for_workspace import (
    MarketplaceCompanyClaimCreateForWorkspace,
)
from ...models.marketplace_company_claim_response import MarketplaceCompanyClaimResponse
from ...types import Response


def _get_kwargs(
    *,
    body: MarketplaceCompanyClaimCreateForWorkspace,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/supplier/claims",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | MarketplaceCompanyClaimResponse:
    if response.status_code == 200:
        response_200 = MarketplaceCompanyClaimResponse.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | MarketplaceCompanyClaimResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: MarketplaceCompanyClaimCreateForWorkspace,
) -> Response[Error | MarketplaceCompanyClaimResponse]:
    """Start a supplier profile claim

     Start verification for an existing supplier profile. Use the returned claim to follow the
    verification process.

    Args:
        body (MarketplaceCompanyClaimCreateForWorkspace):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MarketplaceCompanyClaimResponse]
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
    body: MarketplaceCompanyClaimCreateForWorkspace,
) -> Error | MarketplaceCompanyClaimResponse | None:
    """Start a supplier profile claim

     Start verification for an existing supplier profile. Use the returned claim to follow the
    verification process.

    Args:
        body (MarketplaceCompanyClaimCreateForWorkspace):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MarketplaceCompanyClaimResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: MarketplaceCompanyClaimCreateForWorkspace,
) -> Response[Error | MarketplaceCompanyClaimResponse]:
    """Start a supplier profile claim

     Start verification for an existing supplier profile. Use the returned claim to follow the
    verification process.

    Args:
        body (MarketplaceCompanyClaimCreateForWorkspace):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MarketplaceCompanyClaimResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: MarketplaceCompanyClaimCreateForWorkspace,
) -> Error | MarketplaceCompanyClaimResponse | None:
    """Start a supplier profile claim

     Start verification for an existing supplier profile. Use the returned claim to follow the
    verification process.

    Args:
        body (MarketplaceCompanyClaimCreateForWorkspace):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MarketplaceCompanyClaimResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
