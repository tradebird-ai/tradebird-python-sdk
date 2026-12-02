from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.knowledge_processing import KnowledgeProcessing
from ...types import Response


def _get_kwargs(
    source_id: UUID,
    version_id: UUID,
    *,
    idempotency_key: str,
    x_tenant_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    headers["X-Tenant-Id"] = x_tenant_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/knowledge/{source_id}/versions/{version_id}/retry".format(
            source_id=quote(str(source_id), safe=""),
            version_id=quote(str(version_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | KnowledgeProcessing:
    if response.status_code == 200:
        response_200 = KnowledgeProcessing.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | KnowledgeProcessing]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    source_id: UUID,
    version_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    idempotency_key: str,
    x_tenant_id: str,
) -> Response[Error | KnowledgeProcessing]:
    """Retry processing a knowledge version

    Args:
        source_id (UUID):
        version_id (UUID):
        idempotency_key (str):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | KnowledgeProcessing]
    """

    kwargs = _get_kwargs(
        source_id=source_id,
        version_id=version_id,
        idempotency_key=idempotency_key,
        x_tenant_id=x_tenant_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    source_id: UUID,
    version_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    idempotency_key: str,
    x_tenant_id: str,
) -> Error | KnowledgeProcessing | None:
    """Retry processing a knowledge version

    Args:
        source_id (UUID):
        version_id (UUID):
        idempotency_key (str):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | KnowledgeProcessing
    """

    return sync_detailed(
        source_id=source_id,
        version_id=version_id,
        client=client,
        idempotency_key=idempotency_key,
        x_tenant_id=x_tenant_id,
    ).parsed


async def asyncio_detailed(
    source_id: UUID,
    version_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    idempotency_key: str,
    x_tenant_id: str,
) -> Response[Error | KnowledgeProcessing]:
    """Retry processing a knowledge version

    Args:
        source_id (UUID):
        version_id (UUID):
        idempotency_key (str):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | KnowledgeProcessing]
    """

    kwargs = _get_kwargs(
        source_id=source_id,
        version_id=version_id,
        idempotency_key=idempotency_key,
        x_tenant_id=x_tenant_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    source_id: UUID,
    version_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    idempotency_key: str,
    x_tenant_id: str,
) -> Error | KnowledgeProcessing | None:
    """Retry processing a knowledge version

    Args:
        source_id (UUID):
        version_id (UUID):
        idempotency_key (str):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | KnowledgeProcessing
    """

    return (
        await asyncio_detailed(
            source_id=source_id,
            version_id=version_id,
            client=client,
            idempotency_key=idempotency_key,
            x_tenant_id=x_tenant_id,
        )
    ).parsed
