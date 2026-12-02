from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.network_context import NetworkContext
from ...models.network_context_input import NetworkContextInput
from ...models.network_error import NetworkError
from ...types import Response


def _get_kwargs(
    *,
    body: NetworkContextInput,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/network/anonymous/context",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> NetworkContext | NetworkError:
    if response.status_code == 200:
        response_200 = NetworkContext.from_dict(response.json())

        return response_200

    response_default = NetworkError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[NetworkContext | NetworkError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: NetworkContextInput,
) -> Response[NetworkContext | NetworkError]:
    """Open an anonymous buyer context

     Open an anonymous continuation for one published company. No identity is shared and no agent or
    business operation runs. Retain the returned token before making requests; request keys cannot
    recover it.

    Args:
        body (NetworkContextInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[NetworkContext | NetworkError]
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
    body: NetworkContextInput,
) -> NetworkContext | NetworkError | None:
    """Open an anonymous buyer context

     Open an anonymous continuation for one published company. No identity is shared and no agent or
    business operation runs. Retain the returned token before making requests; request keys cannot
    recover it.

    Args:
        body (NetworkContextInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        NetworkContext | NetworkError
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: NetworkContextInput,
) -> Response[NetworkContext | NetworkError]:
    """Open an anonymous buyer context

     Open an anonymous continuation for one published company. No identity is shared and no agent or
    business operation runs. Retain the returned token before making requests; request keys cannot
    recover it.

    Args:
        body (NetworkContextInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[NetworkContext | NetworkError]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: NetworkContextInput,
) -> NetworkContext | NetworkError | None:
    """Open an anonymous buyer context

     Open an anonymous continuation for one published company. No identity is shared and no agent or
    business operation runs. Retain the returned token before making requests; request keys cannot
    recover it.

    Args:
        body (NetworkContextInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        NetworkContext | NetworkError
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
