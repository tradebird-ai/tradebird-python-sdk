from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.network_error import NetworkError
from ...models.network_request import NetworkRequest
from ...models.network_tool_input import NetworkToolInput
from ...types import Response


def _get_kwargs(
    *,
    body: NetworkToolInput,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/network/anonymous/tools/execute",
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
    body: NetworkToolInput,
) -> Response[NetworkError | NetworkRequest]:
    """Request a company tool action as an anonymous buyer

     Submit the exact published tool arguments and the company-bound context token in the body. Current
    company policy still applies. Save the response request ID and use [Get an anonymous buyer
    request](#tag/buyer-conversations/POST/network/anonymous/requests/read) to follow its status.
    Protected capabilities require identified access.

    Args:
        body (NetworkToolInput): Invoke the exact published company tool in the buyer's existing
            conversation or an explicitly anonymous context. For anonymous public capabilities supply
            context_token and use its context id as conversation_id. Current sharing and source rules
            still apply. An OAuth connection alone does not share identity. Arguments must match the
            inspected tool schema. Reuse the exact request key and payload after transport failure.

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
    body: NetworkToolInput,
) -> NetworkError | NetworkRequest | None:
    """Request a company tool action as an anonymous buyer

     Submit the exact published tool arguments and the company-bound context token in the body. Current
    company policy still applies. Save the response request ID and use [Get an anonymous buyer
    request](#tag/buyer-conversations/POST/network/anonymous/requests/read) to follow its status.
    Protected capabilities require identified access.

    Args:
        body (NetworkToolInput): Invoke the exact published company tool in the buyer's existing
            conversation or an explicitly anonymous context. For anonymous public capabilities supply
            context_token and use its context id as conversation_id. Current sharing and source rules
            still apply. An OAuth connection alone does not share identity. Arguments must match the
            inspected tool schema. Reuse the exact request key and payload after transport failure.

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
    body: NetworkToolInput,
) -> Response[NetworkError | NetworkRequest]:
    """Request a company tool action as an anonymous buyer

     Submit the exact published tool arguments and the company-bound context token in the body. Current
    company policy still applies. Save the response request ID and use [Get an anonymous buyer
    request](#tag/buyer-conversations/POST/network/anonymous/requests/read) to follow its status.
    Protected capabilities require identified access.

    Args:
        body (NetworkToolInput): Invoke the exact published company tool in the buyer's existing
            conversation or an explicitly anonymous context. For anonymous public capabilities supply
            context_token and use its context id as conversation_id. Current sharing and source rules
            still apply. An OAuth connection alone does not share identity. Arguments must match the
            inspected tool schema. Reuse the exact request key and payload after transport failure.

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
    body: NetworkToolInput,
) -> NetworkError | NetworkRequest | None:
    """Request a company tool action as an anonymous buyer

     Submit the exact published tool arguments and the company-bound context token in the body. Current
    company policy still applies. Save the response request ID and use [Get an anonymous buyer
    request](#tag/buyer-conversations/POST/network/anonymous/requests/read) to follow its status.
    Protected capabilities require identified access.

    Args:
        body (NetworkToolInput): Invoke the exact published company tool in the buyer's existing
            conversation or an explicitly anonymous context. For anonymous public capabilities supply
            context_token and use its context id as conversation_id. Current sharing and source rules
            still apply. An OAuth connection alone does not share identity. Arguments must match the
            inspected tool schema. Reuse the exact request key and payload after transport failure.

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
