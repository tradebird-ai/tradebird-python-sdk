from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.received_knowledge_share_page import ReceivedKnowledgeSharePage
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    limit: int | Unset = 20,
    cursor: UUID | Unset = UNSET,
    session_id: UUID | Unset = UNSET,
    x_tenant_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Tenant-Id"] = x_tenant_id

    params: dict[str, Any] = {}

    params["limit"] = limit

    json_cursor: str | Unset = UNSET
    if not isinstance(cursor, Unset):
        json_cursor = str(cursor)
    params["cursor"] = json_cursor

    json_session_id: str | Unset = UNSET
    if not isinstance(session_id, Unset):
        json_session_id = str(session_id)
    params["session_id"] = json_session_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspace/knowledge/received",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | ReceivedKnowledgeSharePage:
    if response.status_code == 200:
        response_200 = ReceivedKnowledgeSharePage.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | ReceivedKnowledgeSharePage]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 20,
    cursor: UUID | Unset = UNSET,
    session_id: UUID | Unset = UNSET,
    x_tenant_id: str,
) -> Response[Error | ReceivedKnowledgeSharePage]:
    """List received knowledge

     List active received knowledge disclosures under current knowledge:read. A conversation-bound share
    also requires conversations:read and current participation, or explicit company share and session
    grants. Filters apply before pagination. Shares do not grant access to the source workspace or other
    versions.

    Args:
        limit (int | Unset):  Default: 20.
        cursor (UUID | Unset):
        session_id (UUID | Unset):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ReceivedKnowledgeSharePage]
    """

    kwargs = _get_kwargs(
        limit=limit,
        cursor=cursor,
        session_id=session_id,
        x_tenant_id=x_tenant_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 20,
    cursor: UUID | Unset = UNSET,
    session_id: UUID | Unset = UNSET,
    x_tenant_id: str,
) -> Error | ReceivedKnowledgeSharePage | None:
    """List received knowledge

     List active received knowledge disclosures under current knowledge:read. A conversation-bound share
    also requires conversations:read and current participation, or explicit company share and session
    grants. Filters apply before pagination. Shares do not grant access to the source workspace or other
    versions.

    Args:
        limit (int | Unset):  Default: 20.
        cursor (UUID | Unset):
        session_id (UUID | Unset):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ReceivedKnowledgeSharePage
    """

    return sync_detailed(
        client=client,
        limit=limit,
        cursor=cursor,
        session_id=session_id,
        x_tenant_id=x_tenant_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 20,
    cursor: UUID | Unset = UNSET,
    session_id: UUID | Unset = UNSET,
    x_tenant_id: str,
) -> Response[Error | ReceivedKnowledgeSharePage]:
    """List received knowledge

     List active received knowledge disclosures under current knowledge:read. A conversation-bound share
    also requires conversations:read and current participation, or explicit company share and session
    grants. Filters apply before pagination. Shares do not grant access to the source workspace or other
    versions.

    Args:
        limit (int | Unset):  Default: 20.
        cursor (UUID | Unset):
        session_id (UUID | Unset):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ReceivedKnowledgeSharePage]
    """

    kwargs = _get_kwargs(
        limit=limit,
        cursor=cursor,
        session_id=session_id,
        x_tenant_id=x_tenant_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 20,
    cursor: UUID | Unset = UNSET,
    session_id: UUID | Unset = UNSET,
    x_tenant_id: str,
) -> Error | ReceivedKnowledgeSharePage | None:
    """List received knowledge

     List active received knowledge disclosures under current knowledge:read. A conversation-bound share
    also requires conversations:read and current participation, or explicit company share and session
    grants. Filters apply before pagination. Shares do not grant access to the source workspace or other
    versions.

    Args:
        limit (int | Unset):  Default: 20.
        cursor (UUID | Unset):
        session_id (UUID | Unset):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ReceivedKnowledgeSharePage
    """

    return (
        await asyncio_detailed(
            client=client,
            limit=limit,
            cursor=cursor,
            session_id=session_id,
            x_tenant_id=x_tenant_id,
        )
    ).parsed
