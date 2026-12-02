from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.shared_knowledge_version import SharedKnowledgeVersion
from ...types import Response


def _get_kwargs(
    id: UUID,
    *,
    x_tenant_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Tenant-Id"] = x_tenant_id

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspace/knowledge/received/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | SharedKnowledgeVersion:
    if response.status_code == 200:
        response_200 = SharedKnowledgeVersion.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | SharedKnowledgeVersion]:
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
    x_tenant_id: str,
) -> Response[Error | SharedKnowledgeVersion]:
    """Read received knowledge

     Read only the exact version and files explicitly disclosed to this workspace, with the approved
    title/summary. Later source metadata, private paths, sources, authors and earlier/later versions are
    excluded. Legacy disclosures without a retained approved title return an empty title. Current
    knowledge:read, share and conversation authority are rechecked.

    Args:
        id (UUID):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SharedKnowledgeVersion]
    """

    kwargs = _get_kwargs(
        id=id,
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
    x_tenant_id: str,
) -> Error | SharedKnowledgeVersion | None:
    """Read received knowledge

     Read only the exact version and files explicitly disclosed to this workspace, with the approved
    title/summary. Later source metadata, private paths, sources, authors and earlier/later versions are
    excluded. Legacy disclosures without a retained approved title return an empty title. Current
    knowledge:read, share and conversation authority are rechecked.

    Args:
        id (UUID):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SharedKnowledgeVersion
    """

    return sync_detailed(
        id=id,
        client=client,
        x_tenant_id=x_tenant_id,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_tenant_id: str,
) -> Response[Error | SharedKnowledgeVersion]:
    """Read received knowledge

     Read only the exact version and files explicitly disclosed to this workspace, with the approved
    title/summary. Later source metadata, private paths, sources, authors and earlier/later versions are
    excluded. Legacy disclosures without a retained approved title return an empty title. Current
    knowledge:read, share and conversation authority are rechecked.

    Args:
        id (UUID):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SharedKnowledgeVersion]
    """

    kwargs = _get_kwargs(
        id=id,
        x_tenant_id=x_tenant_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_tenant_id: str,
) -> Error | SharedKnowledgeVersion | None:
    """Read received knowledge

     Read only the exact version and files explicitly disclosed to this workspace, with the approved
    title/summary. Later source metadata, private paths, sources, authors and earlier/later versions are
    excluded. Legacy disclosures without a retained approved title return an empty title. Current
    knowledge:read, share and conversation authority are rechecked.

    Args:
        id (UUID):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SharedKnowledgeVersion
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            x_tenant_id=x_tenant_id,
        )
    ).parsed
