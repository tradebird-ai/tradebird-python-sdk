from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.create_feedback_request import CreateFeedbackRequest
from ...models.error import Error
from ...models.feedback import Feedback
from ...types import Response


def _get_kwargs(
    *,
    body: CreateFeedbackRequest,
    idempotency_key: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/personal/feedback",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | Feedback:
    if response.status_code == 200:
        response_200 = Feedback.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | Feedback]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateFeedbackRequest,
    idempotency_key: str,
) -> Response[Error | Feedback]:
    """Create personal feedback

     Own product feedback. App feedback requires account:read/write; message feedback requires
    conversations:read/write and current access to its source conversation/work. Feedback never grants
    access to that source.

    Args:
        idempotency_key (str):
        body (CreateFeedbackRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Feedback]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: CreateFeedbackRequest,
    idempotency_key: str,
) -> Error | Feedback | None:
    """Create personal feedback

     Own product feedback. App feedback requires account:read/write; message feedback requires
    conversations:read/write and current access to its source conversation/work. Feedback never grants
    access to that source.

    Args:
        idempotency_key (str):
        body (CreateFeedbackRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Feedback
    """

    return sync_detailed(
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateFeedbackRequest,
    idempotency_key: str,
) -> Response[Error | Feedback]:
    """Create personal feedback

     Own product feedback. App feedback requires account:read/write; message feedback requires
    conversations:read/write and current access to its source conversation/work. Feedback never grants
    access to that source.

    Args:
        idempotency_key (str):
        body (CreateFeedbackRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Feedback]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: CreateFeedbackRequest,
    idempotency_key: str,
) -> Error | Feedback | None:
    """Create personal feedback

     Own product feedback. App feedback requires account:read/write; message feedback requires
    conversations:read/write and current access to its source conversation/work. Feedback never grants
    access to that source.

    Args:
        idempotency_key (str):
        body (CreateFeedbackRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Feedback
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
