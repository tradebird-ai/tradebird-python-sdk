from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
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
        "url": "/api/v1/network/feedback/identified",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | NetworkFeedbackReceipt:
    if response.status_code == 200:
        response_200 = NetworkFeedbackReceipt.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | NetworkFeedbackReceipt]:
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
) -> Response[Error | NetworkFeedbackReceipt]:
    """Submit identified buyer network feedback

     Submit or update the authenticated actor's optional feedback about accessible public material or
    their own company conversation. The client surface records agent-mediated authorship. This does not
    share identity, create a lead or send another business message. Problem reports remain platform-
    only.

    Args:
        body (NetworkFeedbackInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | NetworkFeedbackReceipt]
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
) -> Error | NetworkFeedbackReceipt | None:
    """Submit identified buyer network feedback

     Submit or update the authenticated actor's optional feedback about accessible public material or
    their own company conversation. The client surface records agent-mediated authorship. This does not
    share identity, create a lead or send another business message. Problem reports remain platform-
    only.

    Args:
        body (NetworkFeedbackInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | NetworkFeedbackReceipt
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: NetworkFeedbackInput,
) -> Response[Error | NetworkFeedbackReceipt]:
    """Submit identified buyer network feedback

     Submit or update the authenticated actor's optional feedback about accessible public material or
    their own company conversation. The client surface records agent-mediated authorship. This does not
    share identity, create a lead or send another business message. Problem reports remain platform-
    only.

    Args:
        body (NetworkFeedbackInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | NetworkFeedbackReceipt]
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
) -> Error | NetworkFeedbackReceipt | None:
    """Submit identified buyer network feedback

     Submit or update the authenticated actor's optional feedback about accessible public material or
    their own company conversation. The client surface records agent-mediated authorship. This does not
    share identity, create a lead or send another business message. Problem reports remain platform-
    only.

    Args:
        body (NetworkFeedbackInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | NetworkFeedbackReceipt
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
