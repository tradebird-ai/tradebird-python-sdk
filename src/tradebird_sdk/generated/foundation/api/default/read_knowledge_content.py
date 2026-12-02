from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.knowledge_content import KnowledgeContent
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: UUID,
    *,
    version_id: UUID | Unset = UNSET,
    offset: int | Unset = UNSET,
    limit: int | Unset = UNSET,
    x_tenant_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Tenant-Id"] = x_tenant_id

    params: dict[str, Any] = {}

    json_version_id: str | Unset = UNSET
    if not isinstance(version_id, Unset):
        json_version_id = str(version_id)
    params["version_id"] = json_version_id

    params["offset"] = offset

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspace/knowledge/{id}/content".format(
            id=quote(str(id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | KnowledgeContent:
    if response.status_code == 200:
        response_200 = KnowledgeContent.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | KnowledgeContent]:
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
    version_id: UUID | Unset = UNSET,
    offset: int | Unset = UNSET,
    limit: int | Unset = UNSET,
    x_tenant_id: str,
) -> Response[Error | KnowledgeContent]:
    """Read the contents of a knowledge item

    Args:
        id (UUID):
        version_id (UUID | Unset):
        offset (int | Unset):
        limit (int | Unset):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | KnowledgeContent]
    """

    kwargs = _get_kwargs(
        id=id,
        version_id=version_id,
        offset=offset,
        limit=limit,
        x_tenant_id=x_tenant_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    version_id: UUID | Unset = UNSET,
    offset: int | Unset = UNSET,
    limit: int | Unset = UNSET,
    x_tenant_id: str,
) -> Error | KnowledgeContent | None:
    """Read the contents of a knowledge item

    Args:
        id (UUID):
        version_id (UUID | Unset):
        offset (int | Unset):
        limit (int | Unset):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | KnowledgeContent
    """

    return sync_detailed(
        id=id,
        client=client,
        version_id=version_id,
        offset=offset,
        limit=limit,
        x_tenant_id=x_tenant_id,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    version_id: UUID | Unset = UNSET,
    offset: int | Unset = UNSET,
    limit: int | Unset = UNSET,
    x_tenant_id: str,
) -> Response[Error | KnowledgeContent]:
    """Read the contents of a knowledge item

    Args:
        id (UUID):
        version_id (UUID | Unset):
        offset (int | Unset):
        limit (int | Unset):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | KnowledgeContent]
    """

    kwargs = _get_kwargs(
        id=id,
        version_id=version_id,
        offset=offset,
        limit=limit,
        x_tenant_id=x_tenant_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    version_id: UUID | Unset = UNSET,
    offset: int | Unset = UNSET,
    limit: int | Unset = UNSET,
    x_tenant_id: str,
) -> Error | KnowledgeContent | None:
    """Read the contents of a knowledge item

    Args:
        id (UUID):
        version_id (UUID | Unset):
        offset (int | Unset):
        limit (int | Unset):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | KnowledgeContent
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            version_id=version_id,
            offset=offset,
            limit=limit,
            x_tenant_id=x_tenant_id,
        )
    ).parsed
