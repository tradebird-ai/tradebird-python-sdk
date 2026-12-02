from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.network_error import NetworkError
from ...models.network_request import NetworkRequest
from ...models.network_request_lookup import NetworkRequestLookup
from ...types import Response


def _get_kwargs(
    *,
    body: NetworkRequestLookup,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/network/anonymous/requests/read",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> NetworkError | NetworkRequest:
    if response.status_code == 200:
        response_200 = NetworkRequest.from_dict(response.json())

        return response_200

    response_default = NetworkError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[NetworkError | NetworkRequest]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: NetworkRequestLookup,
) -> Response[NetworkError | NetworkRequest]:
    """Get an anonymous buyer request

     Read the saved buyer-facing status or result of a request using the company-bound context token.
    Send the token in the body. This call reads the request's state.

    Args:
        body (NetworkRequestLookup):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[NetworkError | NetworkRequest]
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
    body: NetworkRequestLookup,
) -> NetworkError | NetworkRequest | None:
    """Get an anonymous buyer request

     Read the saved buyer-facing status or result of a request using the company-bound context token.
    Send the token in the body. This call reads the request's state.

    Args:
        body (NetworkRequestLookup):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        NetworkError | NetworkRequest
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: NetworkRequestLookup,
) -> Response[NetworkError | NetworkRequest]:
    """Get an anonymous buyer request

     Read the saved buyer-facing status or result of a request using the company-bound context token.
    Send the token in the body. This call reads the request's state.

    Args:
        body (NetworkRequestLookup):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[NetworkError | NetworkRequest]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: NetworkRequestLookup,
) -> NetworkError | NetworkRequest | None:
    """Get an anonymous buyer request

     Read the saved buyer-facing status or result of a request using the company-bound context token.
    Send the token in the body. This call reads the request's state.

    Args:
        body (NetworkRequestLookup):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        NetworkError | NetworkRequest
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
