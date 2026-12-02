from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.company_credit_purchase import CompanyCreditPurchase
from ...models.create_company_credit_purchase import CreateCompanyCreditPurchase
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    *,
    body: CreateCompanyCreditPurchase,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/billing/purchases",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CompanyCreditPurchase | Error | None:
    if response.status_code == 200:
        response_200 = CompanyCreditPurchase.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())

        return response_409

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[CompanyCreditPurchase | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateCompanyCreditPurchase,
) -> Response[CompanyCreditPurchase | Error]:
    """Start a purchase of company credits

     Start a subscription or prepaid purchase. Follow the returned secure handoff when needed and check
    the purchase ID with [Get a company credit purchase](#tag/billing-and-
    models/GET/workspace/billing/purchases/{purchase_id}).

    Args:
        body (CreateCompanyCreditPurchase):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CompanyCreditPurchase | Error]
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
    body: CreateCompanyCreditPurchase,
) -> CompanyCreditPurchase | Error | None:
    """Start a purchase of company credits

     Start a subscription or prepaid purchase. Follow the returned secure handoff when needed and check
    the purchase ID with [Get a company credit purchase](#tag/billing-and-
    models/GET/workspace/billing/purchases/{purchase_id}).

    Args:
        body (CreateCompanyCreditPurchase):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CompanyCreditPurchase | Error
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateCompanyCreditPurchase,
) -> Response[CompanyCreditPurchase | Error]:
    """Start a purchase of company credits

     Start a subscription or prepaid purchase. Follow the returned secure handoff when needed and check
    the purchase ID with [Get a company credit purchase](#tag/billing-and-
    models/GET/workspace/billing/purchases/{purchase_id}).

    Args:
        body (CreateCompanyCreditPurchase):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CompanyCreditPurchase | Error]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: CreateCompanyCreditPurchase,
) -> CompanyCreditPurchase | Error | None:
    """Start a purchase of company credits

     Start a subscription or prepaid purchase. Follow the returned secure handoff when needed and check
    the purchase ID with [Get a company credit purchase](#tag/billing-and-
    models/GET/workspace/billing/purchases/{purchase_id}).

    Args:
        body (CreateCompanyCreditPurchase):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CompanyCreditPurchase | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
