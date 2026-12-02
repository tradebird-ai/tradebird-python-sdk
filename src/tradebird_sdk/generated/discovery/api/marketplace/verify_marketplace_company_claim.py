from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.marketplace_company_claim_response import MarketplaceCompanyClaimResponse
from ...models.marketplace_company_claim_verify import MarketplaceCompanyClaimVerify
from ...types import Response


def _get_kwargs(
    claim_id: UUID,
    *,
    body: MarketplaceCompanyClaimVerify,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/marketplace/company-claims/{claim_id}/verify".format(
            claim_id=quote(str(claim_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | MarketplaceCompanyClaimResponse | None:
    if response.status_code == 200:
        response_200 = MarketplaceCompanyClaimResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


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
    claim_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: MarketplaceCompanyClaimVerify,
) -> Response[Error | MarketplaceCompanyClaimResponse]:
    """Verify a company profile claim

     Use the claim ID from [Start a public company profile claim](#tag/find-
    companies/POST/marketplace/companies/{companySlug}/claims) and the verification code sent to the
    authorized address. The signed-in verification links the claim to a workspace.

    Args:
        claim_id (UUID):
        body (MarketplaceCompanyClaimVerify):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MarketplaceCompanyClaimResponse]
    """

    kwargs = _get_kwargs(
        claim_id=claim_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    claim_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: MarketplaceCompanyClaimVerify,
) -> Error | MarketplaceCompanyClaimResponse | None:
    """Verify a company profile claim

     Use the claim ID from [Start a public company profile claim](#tag/find-
    companies/POST/marketplace/companies/{companySlug}/claims) and the verification code sent to the
    authorized address. The signed-in verification links the claim to a workspace.

    Args:
        claim_id (UUID):
        body (MarketplaceCompanyClaimVerify):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MarketplaceCompanyClaimResponse
    """

    return sync_detailed(
        claim_id=claim_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    claim_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: MarketplaceCompanyClaimVerify,
) -> Response[Error | MarketplaceCompanyClaimResponse]:
    """Verify a company profile claim

     Use the claim ID from [Start a public company profile claim](#tag/find-
    companies/POST/marketplace/companies/{companySlug}/claims) and the verification code sent to the
    authorized address. The signed-in verification links the claim to a workspace.

    Args:
        claim_id (UUID):
        body (MarketplaceCompanyClaimVerify):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MarketplaceCompanyClaimResponse]
    """

    kwargs = _get_kwargs(
        claim_id=claim_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    claim_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: MarketplaceCompanyClaimVerify,
) -> Error | MarketplaceCompanyClaimResponse | None:
    """Verify a company profile claim

     Use the claim ID from [Start a public company profile claim](#tag/find-
    companies/POST/marketplace/companies/{companySlug}/claims) and the verification code sent to the
    authorized address. The signed-in verification links the claim to a workspace.

    Args:
        claim_id (UUID):
        body (MarketplaceCompanyClaimVerify):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MarketplaceCompanyClaimResponse
    """

    return (
        await asyncio_detailed(
            claim_id=claim_id,
            client=client,
            body=body,
        )
    ).parsed
