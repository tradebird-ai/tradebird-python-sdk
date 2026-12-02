from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.account_company import AccountCompany
from ...models.account_company_create import AccountCompanyCreate
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    *,
    body: AccountCompanyCreate,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/account/companies",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AccountCompany | Error:
    if response.status_code == 200:
        response_200 = AccountCompany.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AccountCompany | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AccountCompanyCreate,
) -> Response[AccountCompany | Error]:
    """Create a company workspace

     Create one ordinary company with the caller as owner. Reuse request_key on retries. Does not send an
    inquiry or grant workspace access.

    Args:
        body (AccountCompanyCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccountCompany | Error]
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
    body: AccountCompanyCreate,
) -> AccountCompany | Error | None:
    """Create a company workspace

     Create one ordinary company with the caller as owner. Reuse request_key on retries. Does not send an
    inquiry or grant workspace access.

    Args:
        body (AccountCompanyCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccountCompany | Error
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AccountCompanyCreate,
) -> Response[AccountCompany | Error]:
    """Create a company workspace

     Create one ordinary company with the caller as owner. Reuse request_key on retries. Does not send an
    inquiry or grant workspace access.

    Args:
        body (AccountCompanyCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccountCompany | Error]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: AccountCompanyCreate,
) -> AccountCompany | Error | None:
    """Create a company workspace

     Create one ordinary company with the caller as owner. Reuse request_key on retries. Does not send an
    inquiry or grant workspace access.

    Args:
        body (AccountCompanyCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccountCompany | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
