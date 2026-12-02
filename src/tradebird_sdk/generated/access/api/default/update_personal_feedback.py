from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.feedback import Feedback
from ...models.update_feedback_request import UpdateFeedbackRequest
from ...types import Response


def _get_kwargs(
    id: UUID,
    *,
    body: UpdateFeedbackRequest,
    idempotency_key: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v1/workspace/personal/feedback/{id}".format(
            id=quote(str(id), safe=""),
        ),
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
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateFeedbackRequest,
    idempotency_key: str,
) -> Response[Error | Feedback]:
    """Update personal feedback

     Own product feedback. App feedback requires account:read/write; message feedback requires
    conversations:read/write and current access to its source conversation/work. Feedback never grants
    access to that source.

    Args:
        id (UUID):
        idempotency_key (str):
        body (UpdateFeedbackRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Feedback]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateFeedbackRequest,
    idempotency_key: str,
) -> Error | Feedback | None:
    """Update personal feedback

     Own product feedback. App feedback requires account:read/write; message feedback requires
    conversations:read/write and current access to its source conversation/work. Feedback never grants
    access to that source.

    Args:
        id (UUID):
        idempotency_key (str):
        body (UpdateFeedbackRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Feedback
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateFeedbackRequest,
    idempotency_key: str,
) -> Response[Error | Feedback]:
    """Update personal feedback

     Own product feedback. App feedback requires account:read/write; message feedback requires
    conversations:read/write and current access to its source conversation/work. Feedback never grants
    access to that source.

    Args:
        id (UUID):
        idempotency_key (str):
        body (UpdateFeedbackRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Feedback]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateFeedbackRequest,
    idempotency_key: str,
) -> Error | Feedback | None:
    """Update personal feedback

     Own product feedback. App feedback requires account:read/write; message feedback requires
    conversations:read/write and current access to its source conversation/work. Feedback never grants
    access to that source.

    Args:
        id (UUID):
        idempotency_key (str):
        body (UpdateFeedbackRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Feedback
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
