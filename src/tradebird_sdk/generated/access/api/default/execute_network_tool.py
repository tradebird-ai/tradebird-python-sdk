from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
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
        "url": "/api/v1/network/tools/execute",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | NetworkRequest:
    if response.status_code == 200:
        response_200 = NetworkRequest.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | NetworkRequest]:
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
) -> Response[Error | NetworkRequest]:
    """Request a company tool action

     Request an inspected effectful company tool under current buyer, company and operation approval
    rules. A declared tool never bypasses approval. Unknown outcomes are reconciled, not blindly
    retried.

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
        Response[Error | NetworkRequest]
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
) -> Error | NetworkRequest | None:
    """Request a company tool action

     Request an inspected effectful company tool under current buyer, company and operation approval
    rules. A declared tool never bypasses approval. Unknown outcomes are reconciled, not blindly
    retried.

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
        Error | NetworkRequest
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: NetworkToolInput,
) -> Response[Error | NetworkRequest]:
    """Request a company tool action

     Request an inspected effectful company tool under current buyer, company and operation approval
    rules. A declared tool never bypasses approval. Unknown outcomes are reconciled, not blindly
    retried.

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
        Response[Error | NetworkRequest]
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
) -> Error | NetworkRequest | None:
    """Request a company tool action

     Request an inspected effectful company tool under current buyer, company and operation approval
    rules. A declared tool never bypasses approval. Unknown outcomes are reconciled, not blindly
    retried.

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
        Error | NetworkRequest
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
