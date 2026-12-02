from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.network_agent import NetworkAgent
from ...models.network_error import NetworkError
from ...types import Response


def _get_kwargs(
    company_slug: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/network/companies/{company_slug}/agent".format(
            company_slug=quote(str(company_slug), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> NetworkAgent | NetworkError:
    if response.status_code == 200:
        response_200 = NetworkAgent.from_dict(response.json())

        return response_200

    response_default = NetworkError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[NetworkAgent | NetworkError]:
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
) -> Response[NetworkAgent | NetworkError]:
    """Get a published company agent

     Read the current published company agent, its public material and advertised tools. No private
    workspace, qualification criteria or protected material is returned.

    Args:
        company_slug (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[NetworkAgent | NetworkError]
    """

    kwargs = _get_kwargs(
        company_slug=company_slug,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    company_slug: str,
    *,
    client: AuthenticatedClient | Client,
) -> NetworkAgent | NetworkError | None:
    """Get a published company agent

     Read the current published company agent, its public material and advertised tools. No private
    workspace, qualification criteria or protected material is returned.

    Args:
        company_slug (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        NetworkAgent | NetworkError
    """

    return sync_detailed(
        company_slug=company_slug,
        client=client,
    ).parsed


async def asyncio_detailed(
    company_slug: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[NetworkAgent | NetworkError]:
    """Get a published company agent

     Read the current published company agent, its public material and advertised tools. No private
    workspace, qualification criteria or protected material is returned.

    Args:
        company_slug (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[NetworkAgent | NetworkError]
    """

    kwargs = _get_kwargs(
        company_slug=company_slug,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    company_slug: str,
    *,
    client: AuthenticatedClient | Client,
) -> NetworkAgent | NetworkError | None:
    """Get a published company agent

     Read the current published company agent, its public material and advertised tools. No private
    workspace, qualification criteria or protected material is returned.

    Args:
        company_slug (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        NetworkAgent | NetworkError
    """

    return (
        await asyncio_detailed(
            company_slug=company_slug,
            client=client,
        )
    ).parsed
