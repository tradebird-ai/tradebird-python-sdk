from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.network_error import NetworkError
from ...models.network_feedback_input import NetworkFeedbackInput
from ...models.network_feedback_receipt import NetworkFeedbackReceipt
from ...types import Response


def _get_kwargs(
    *,
    body: NetworkFeedbackInput,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/network/feedback",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> NetworkError | NetworkFeedbackReceipt:
    if response.status_code == 200:
        response_200 = NetworkFeedbackReceipt.from_dict(response.json())

        return response_200

    response_default = NetworkError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[NetworkError | NetworkFeedbackReceipt]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: NetworkFeedbackInput,
) -> Response[NetworkError | NetworkFeedbackReceipt]:
    """Submit buyer network feedback

     Optional private feedback or a platform-only problem report about accessible public material.
    Anonymous submissions remain unverified. Use a separate request_key from business messages and
    retain the returned edit_token for anonymous edits; receipt keys never grant reading authority.

    Args:
        body (NetworkFeedbackInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[NetworkError | NetworkFeedbackReceipt]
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
    body: NetworkFeedbackInput,
) -> NetworkError | NetworkFeedbackReceipt | None:
    """Submit buyer network feedback

     Optional private feedback or a platform-only problem report about accessible public material.
    Anonymous submissions remain unverified. Use a separate request_key from business messages and
    retain the returned edit_token for anonymous edits; receipt keys never grant reading authority.

    Args:
        body (NetworkFeedbackInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        NetworkError | NetworkFeedbackReceipt
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: NetworkFeedbackInput,
) -> Response[NetworkError | NetworkFeedbackReceipt]:
    """Submit buyer network feedback

     Optional private feedback or a platform-only problem report about accessible public material.
    Anonymous submissions remain unverified. Use a separate request_key from business messages and
    retain the returned edit_token for anonymous edits; receipt keys never grant reading authority.

    Args:
        body (NetworkFeedbackInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[NetworkError | NetworkFeedbackReceipt]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: NetworkFeedbackInput,
) -> NetworkError | NetworkFeedbackReceipt | None:
    """Submit buyer network feedback

     Optional private feedback or a platform-only problem report about accessible public material.
    Anonymous submissions remain unverified. Use a separate request_key from business messages and
    retain the returned edit_token for anonymous edits; receipt keys never grant reading authority.

    Args:
        body (NetworkFeedbackInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        NetworkError | NetworkFeedbackReceipt
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
