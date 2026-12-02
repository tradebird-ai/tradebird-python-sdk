from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.marketplace_company_removal_response import MarketplaceCompanyRemovalResponse
from ...models.marketplace_company_removal_verify import MarketplaceCompanyRemovalVerify
from ...types import Response


def _get_kwargs(
    request_id: UUID,
    *,
    body: MarketplaceCompanyRemovalVerify,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/marketplace/company-removal-requests/{request_id}/verify".format(
            request_id=quote(str(request_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | MarketplaceCompanyRemovalResponse | None:
    if response.status_code == 200:
        response_200 = MarketplaceCompanyRemovalResponse.from_dict(response.json())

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
) -> Response[Error | MarketplaceCompanyRemovalResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    request_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: MarketplaceCompanyRemovalVerify,
) -> Response[Error | MarketplaceCompanyRemovalResponse]:
    """Verify and remove a public company profile

     Use the request ID from [Request removal of a public company profile](#tag/find-
    companies/POST/marketplace/companies/{companySlug}/removal-requests) and the emailed code.
    Successful verification removes the supplier's public profile and associated surface.

    Args:
        request_id (UUID):
        body (MarketplaceCompanyRemovalVerify):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MarketplaceCompanyRemovalResponse]
    """

    kwargs = _get_kwargs(
        request_id=request_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    request_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: MarketplaceCompanyRemovalVerify,
) -> Error | MarketplaceCompanyRemovalResponse | None:
    """Verify and remove a public company profile

     Use the request ID from [Request removal of a public company profile](#tag/find-
    companies/POST/marketplace/companies/{companySlug}/removal-requests) and the emailed code.
    Successful verification removes the supplier's public profile and associated surface.

    Args:
        request_id (UUID):
        body (MarketplaceCompanyRemovalVerify):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MarketplaceCompanyRemovalResponse
    """

    return sync_detailed(
        request_id=request_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    request_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: MarketplaceCompanyRemovalVerify,
) -> Response[Error | MarketplaceCompanyRemovalResponse]:
    """Verify and remove a public company profile

     Use the request ID from [Request removal of a public company profile](#tag/find-
    companies/POST/marketplace/companies/{companySlug}/removal-requests) and the emailed code.
    Successful verification removes the supplier's public profile and associated surface.

    Args:
        request_id (UUID):
        body (MarketplaceCompanyRemovalVerify):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MarketplaceCompanyRemovalResponse]
    """

    kwargs = _get_kwargs(
        request_id=request_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    request_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: MarketplaceCompanyRemovalVerify,
) -> Error | MarketplaceCompanyRemovalResponse | None:
    """Verify and remove a public company profile

     Use the request ID from [Request removal of a public company profile](#tag/find-
    companies/POST/marketplace/companies/{companySlug}/removal-requests) and the emailed code.
    Successful verification removes the supplier's public profile and associated surface.

    Args:
        request_id (UUID):
        body (MarketplaceCompanyRemovalVerify):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MarketplaceCompanyRemovalResponse
    """

    return (
        await asyncio_detailed(
            request_id=request_id,
            client=client,
            body=body,
        )
    ).parsed
