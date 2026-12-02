from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.network_error import NetworkError
from ...models.network_feedback_lookup import NetworkFeedbackLookup
from ...models.network_feedback_view import NetworkFeedbackView
from ...types import Response


def _get_kwargs(
    *,
    body: NetworkFeedbackLookup,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/network/feedback/read",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> NetworkError | NetworkFeedbackView:
    if response.status_code == 200:
        response_200 = NetworkFeedbackView.from_dict(response.json())

        return response_200

    response_default = NetworkError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[NetworkError | NetworkFeedbackView]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: NetworkFeedbackLookup,
) -> Response[NetworkError | NetworkFeedbackView]:
    """Read own buyer network feedback

     Read your own anonymous assessment with its edit token. Tokens belong in the body, never URLs.
    Private targets and unavailable assessments have the same response.

    Args:
        body (NetworkFeedbackLookup): Read by feedback_id, or find your own current assessment by
            exactly one conversation_id or material_path. Target lookup requires authenticated
            ownership; anonymous callers must use feedback_id and edit_token.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[NetworkError | NetworkFeedbackView]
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
    body: NetworkFeedbackLookup,
) -> NetworkError | NetworkFeedbackView | None:
    """Read own buyer network feedback

     Read your own anonymous assessment with its edit token. Tokens belong in the body, never URLs.
    Private targets and unavailable assessments have the same response.

    Args:
        body (NetworkFeedbackLookup): Read by feedback_id, or find your own current assessment by
            exactly one conversation_id or material_path. Target lookup requires authenticated
            ownership; anonymous callers must use feedback_id and edit_token.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        NetworkError | NetworkFeedbackView
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: NetworkFeedbackLookup,
) -> Response[NetworkError | NetworkFeedbackView]:
    """Read own buyer network feedback

     Read your own anonymous assessment with its edit token. Tokens belong in the body, never URLs.
    Private targets and unavailable assessments have the same response.

    Args:
        body (NetworkFeedbackLookup): Read by feedback_id, or find your own current assessment by
            exactly one conversation_id or material_path. Target lookup requires authenticated
            ownership; anonymous callers must use feedback_id and edit_token.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[NetworkError | NetworkFeedbackView]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: NetworkFeedbackLookup,
) -> NetworkError | NetworkFeedbackView | None:
    """Read own buyer network feedback

     Read your own anonymous assessment with its edit token. Tokens belong in the body, never URLs.
    Private targets and unavailable assessments have the same response.

    Args:
        body (NetworkFeedbackLookup): Read by feedback_id, or find your own current assessment by
            exactly one conversation_id or material_path. Target lookup requires authenticated
            ownership; anonymous callers must use feedback_id and edit_token.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        NetworkError | NetworkFeedbackView
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
