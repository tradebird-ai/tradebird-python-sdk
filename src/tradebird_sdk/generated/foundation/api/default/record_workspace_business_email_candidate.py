from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.marketplace_business_email_candidate import MarketplaceBusinessEmailCandidate
from ...models.record_marketplace_business_email_candidate_request import (
    RecordMarketplaceBusinessEmailCandidateRequest,
)
from ...types import Response


def _get_kwargs(
    id: UUID,
    *,
    body: RecordMarketplaceBusinessEmailCandidateRequest,
    idempotency_key: str,
    x_tenant_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    headers["X-Tenant-Id"] = x_tenant_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/marketplace/{id}/business-email-candidates".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | MarketplaceBusinessEmailCandidate:
    if response.status_code == 200:
        response_200 = MarketplaceBusinessEmailCandidate.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | MarketplaceBusinessEmailCandidate]:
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
    body: RecordMarketplaceBusinessEmailCandidateRequest,
    idempotency_key: str,
    x_tenant_id: str,
) -> Response[Error | MarketplaceBusinessEmailCandidate]:
    """Record a company email for review

    Args:
        id (UUID):
        idempotency_key (str):
        x_tenant_id (str):
        body (RecordMarketplaceBusinessEmailCandidateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MarketplaceBusinessEmailCandidate]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        idempotency_key=idempotency_key,
        x_tenant_id=x_tenant_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: RecordMarketplaceBusinessEmailCandidateRequest,
    idempotency_key: str,
    x_tenant_id: str,
) -> Error | MarketplaceBusinessEmailCandidate | None:
    """Record a company email for review

    Args:
        id (UUID):
        idempotency_key (str):
        x_tenant_id (str):
        body (RecordMarketplaceBusinessEmailCandidateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MarketplaceBusinessEmailCandidate
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
        x_tenant_id=x_tenant_id,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: RecordMarketplaceBusinessEmailCandidateRequest,
    idempotency_key: str,
    x_tenant_id: str,
) -> Response[Error | MarketplaceBusinessEmailCandidate]:
    """Record a company email for review

    Args:
        id (UUID):
        idempotency_key (str):
        x_tenant_id (str):
        body (RecordMarketplaceBusinessEmailCandidateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MarketplaceBusinessEmailCandidate]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        idempotency_key=idempotency_key,
        x_tenant_id=x_tenant_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: RecordMarketplaceBusinessEmailCandidateRequest,
    idempotency_key: str,
    x_tenant_id: str,
) -> Error | MarketplaceBusinessEmailCandidate | None:
    """Record a company email for review

    Args:
        id (UUID):
        idempotency_key (str):
        x_tenant_id (str):
        body (RecordMarketplaceBusinessEmailCandidateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MarketplaceBusinessEmailCandidate
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            x_tenant_id=x_tenant_id,
        )
    ).parsed
