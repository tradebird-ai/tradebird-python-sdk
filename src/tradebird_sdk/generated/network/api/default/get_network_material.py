from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.network_error import NetworkError
from ...models.network_material import NetworkMaterial
from ...types import UNSET, Response


def _get_kwargs(
    company_slug: str,
    *,
    path: str,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["path"] = path

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/network/companies/{company_slug}/material".format(
            company_slug=quote(str(company_slug), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> NetworkError | NetworkMaterial:
    if response.status_code == 200:
        response_200 = NetworkMaterial.from_dict(response.json())

        return response_200

    response_default = NetworkError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[NetworkError | NetworkMaterial]:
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
    path: str,
) -> Response[NetworkError | NetworkMaterial]:
    """Get published company material

     Read an explicitly public published page or media. Static content never starts an agent. Protected
    and unknown paths both return not found. Website pages use stable path URLs; this API path parameter
    is a retrieval selector, never a prompt.

    Args:
        company_slug (str):
        path (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[NetworkError | NetworkMaterial]
    """

    kwargs = _get_kwargs(
        company_slug=company_slug,
        path=path,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    company_slug: str,
    *,
    client: AuthenticatedClient | Client,
    path: str,
) -> NetworkError | NetworkMaterial | None:
    """Get published company material

     Read an explicitly public published page or media. Static content never starts an agent. Protected
    and unknown paths both return not found. Website pages use stable path URLs; this API path parameter
    is a retrieval selector, never a prompt.

    Args:
        company_slug (str):
        path (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        NetworkError | NetworkMaterial
    """

    return sync_detailed(
        company_slug=company_slug,
        client=client,
        path=path,
    ).parsed


async def asyncio_detailed(
    company_slug: str,
    *,
    client: AuthenticatedClient | Client,
    path: str,
) -> Response[NetworkError | NetworkMaterial]:
    """Get published company material

     Read an explicitly public published page or media. Static content never starts an agent. Protected
    and unknown paths both return not found. Website pages use stable path URLs; this API path parameter
    is a retrieval selector, never a prompt.

    Args:
        company_slug (str):
        path (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[NetworkError | NetworkMaterial]
    """

    kwargs = _get_kwargs(
        company_slug=company_slug,
        path=path,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    company_slug: str,
    *,
    client: AuthenticatedClient | Client,
    path: str,
) -> NetworkError | NetworkMaterial | None:
    """Get published company material

     Read an explicitly public published page or media. Static content never starts an agent. Protected
    and unknown paths both return not found. Website pages use stable path URLs; this API path parameter
    is a retrieval selector, never a prompt.

    Args:
        company_slug (str):
        path (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        NetworkError | NetworkMaterial
    """

    return (
        await asyncio_detailed(
            company_slug=company_slug,
            client=client,
            path=path,
        )
    ).parsed
