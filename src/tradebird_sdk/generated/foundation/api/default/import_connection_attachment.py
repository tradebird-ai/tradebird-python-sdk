from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.connection_attachment_request import ConnectionAttachmentRequest
from ...models.document_upload_response import DocumentUploadResponse
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    id: UUID,
    *,
    body: ConnectionAttachmentRequest,
    x_tenant_id: str,
    idempotency_key: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Tenant-Id"] = x_tenant_id

    headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/integration-connections/{id}/attachments".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DocumentUploadResponse | Error:
    if response.status_code == 200:
        response_200 = DocumentUploadResponse.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[DocumentUploadResponse | Error]:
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
    body: ConnectionAttachmentRequest,
    x_tenant_id: str,
    idempotency_key: str,
) -> Response[DocumentUploadResponse | Error]:
    """Import an attachment from a connected app

    Args:
        id (UUID):
        x_tenant_id (str):
        idempotency_key (str):
        body (ConnectionAttachmentRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DocumentUploadResponse | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        x_tenant_id=x_tenant_id,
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
    body: ConnectionAttachmentRequest,
    x_tenant_id: str,
    idempotency_key: str,
) -> DocumentUploadResponse | Error | None:
    """Import an attachment from a connected app

    Args:
        id (UUID):
        x_tenant_id (str):
        idempotency_key (str):
        body (ConnectionAttachmentRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DocumentUploadResponse | Error
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
        x_tenant_id=x_tenant_id,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ConnectionAttachmentRequest,
    x_tenant_id: str,
    idempotency_key: str,
) -> Response[DocumentUploadResponse | Error]:
    """Import an attachment from a connected app

    Args:
        id (UUID):
        x_tenant_id (str):
        idempotency_key (str):
        body (ConnectionAttachmentRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DocumentUploadResponse | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        x_tenant_id=x_tenant_id,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ConnectionAttachmentRequest,
    x_tenant_id: str,
    idempotency_key: str,
) -> DocumentUploadResponse | Error | None:
    """Import an attachment from a connected app

    Args:
        id (UUID):
        x_tenant_id (str):
        idempotency_key (str):
        body (ConnectionAttachmentRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DocumentUploadResponse | Error
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
            x_tenant_id=x_tenant_id,
            idempotency_key=idempotency_key,
        )
    ).parsed
