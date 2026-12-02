from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.coding_session import CodingSession
from ...models.error import Error
from ...models.share_coding_session import ShareCodingSession
from ...types import Response


def _get_kwargs(
    project_id: UUID,
    builder_conversation_id: UUID,
    *,
    body: ShareCodingSession,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v1/workspace/agent-projects/{project_id}/builder-conversations/{builder_conversation_id}".format(
            project_id=quote(str(project_id), safe=""),
            builder_conversation_id=quote(str(builder_conversation_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CodingSession | Error:
    if response.status_code == 200:
        response_200 = CodingSession.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[CodingSession | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    project_id: UUID,
    builder_conversation_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ShareCodingSession,
) -> Response[CodingSession | Error]:
    """Change builder conversation sharing

    Args:
        project_id (UUID):
        builder_conversation_id (UUID):
        body (ShareCodingSession):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CodingSession | Error]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        builder_conversation_id=builder_conversation_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    project_id: UUID,
    builder_conversation_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ShareCodingSession,
) -> CodingSession | Error | None:
    """Change builder conversation sharing

    Args:
        project_id (UUID):
        builder_conversation_id (UUID):
        body (ShareCodingSession):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CodingSession | Error
    """

    return sync_detailed(
        project_id=project_id,
        builder_conversation_id=builder_conversation_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    project_id: UUID,
    builder_conversation_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ShareCodingSession,
) -> Response[CodingSession | Error]:
    """Change builder conversation sharing

    Args:
        project_id (UUID):
        builder_conversation_id (UUID):
        body (ShareCodingSession):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CodingSession | Error]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        builder_conversation_id=builder_conversation_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_id: UUID,
    builder_conversation_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ShareCodingSession,
) -> CodingSession | Error | None:
    """Change builder conversation sharing

    Args:
        project_id (UUID):
        builder_conversation_id (UUID):
        body (ShareCodingSession):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CodingSession | Error
    """

    return (
        await asyncio_detailed(
            project_id=project_id,
            builder_conversation_id=builder_conversation_id,
            client=client,
            body=body,
        )
    ).parsed
