from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.marketplace_company_claim_create import MarketplaceCompanyClaimCreate
from ...models.marketplace_company_claim_response import MarketplaceCompanyClaimResponse
from ...types import Response


def _get_kwargs(
    company_slug: str,
    *,
    body: MarketplaceCompanyClaimCreate,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/marketplace/companies/{company_slug}/claims".format(
            company_slug=quote(str(company_slug), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | MarketplaceCompanyClaimResponse | None:
    if response.status_code == 201:
        response_201 = MarketplaceCompanyClaimResponse.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if response.status_code == 410:
        response_410 = Error.from_dict(response.json())

        return response_410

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
    company_slug: str,
    *,
    client: AuthenticatedClient | Client,
    body: MarketplaceCompanyClaimCreate,
) -> Response[Error | MarketplaceCompanyClaimResponse]:
    """Start a public company profile claim

     Request domain-email verification for the company identified by `companySlug`. Use the returned
    claim ID to [verify the claim](#tag/find-companies/POST/marketplace/company-claims/{claimId}/verify)
    after the recipient obtains the code.

    Args:
        company_slug (str):
        body (MarketplaceCompanyClaimCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MarketplaceCompanyClaimResponse]
    """

    kwargs = _get_kwargs(
        company_slug=company_slug,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    company_slug: str,
    *,
    client: AuthenticatedClient | Client,
    body: MarketplaceCompanyClaimCreate,
) -> Error | MarketplaceCompanyClaimResponse | None:
    """Start a public company profile claim

     Request domain-email verification for the company identified by `companySlug`. Use the returned
    claim ID to [verify the claim](#tag/find-companies/POST/marketplace/company-claims/{claimId}/verify)
    after the recipient obtains the code.

    Args:
        company_slug (str):
        body (MarketplaceCompanyClaimCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MarketplaceCompanyClaimResponse
    """

    return sync_detailed(
        company_slug=company_slug,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    company_slug: str,
    *,
    client: AuthenticatedClient | Client,
    body: MarketplaceCompanyClaimCreate,
) -> Response[Error | MarketplaceCompanyClaimResponse]:
    """Start a public company profile claim

     Request domain-email verification for the company identified by `companySlug`. Use the returned
    claim ID to [verify the claim](#tag/find-companies/POST/marketplace/company-claims/{claimId}/verify)
    after the recipient obtains the code.

    Args:
        company_slug (str):
        body (MarketplaceCompanyClaimCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MarketplaceCompanyClaimResponse]
    """

    kwargs = _get_kwargs(
        company_slug=company_slug,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    company_slug: str,
    *,
    client: AuthenticatedClient | Client,
    body: MarketplaceCompanyClaimCreate,
) -> Error | MarketplaceCompanyClaimResponse | None:
    """Start a public company profile claim

     Request domain-email verification for the company identified by `companySlug`. Use the returned
    claim ID to [verify the claim](#tag/find-companies/POST/marketplace/company-claims/{claimId}/verify)
    after the recipient obtains the code.

    Args:
        company_slug (str):
        body (MarketplaceCompanyClaimCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MarketplaceCompanyClaimResponse
    """

    return (
        await asyncio_detailed(
            company_slug=company_slug,
            client=client,
            body=body,
        )
    ).parsed
