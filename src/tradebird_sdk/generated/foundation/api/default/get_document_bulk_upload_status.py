from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.document_bulk_upload_manifest import DocumentBulkUploadManifest
from ...models.document_bulk_upload_status import DocumentBulkUploadStatus
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    *,
    body: DocumentBulkUploadManifest,
    idempotency_key: str,
    x_tenant_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    headers["X-Tenant-Id"] = x_tenant_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/document-uploads/bulk/status",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DocumentBulkUploadStatus | Error:
    if response.status_code == 200:
        response_200 = DocumentBulkUploadStatus.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[DocumentBulkUploadStatus | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: DocumentBulkUploadManifest,
    idempotency_key: str,
    x_tenant_id: str,
) -> Response[DocumentBulkUploadStatus | Error]:
    """Get document bulk upload status

     Inspect the exact original credential/key/bulk manifest without retransmitting bytes. Current
    destination access is required while reserved; accepted receipts require current access to every
    document. Cleanup status remains observable after destination access is withdrawn. Historical
    batches without this receipt cannot be adopted.

    Args:
        idempotency_key (str):
        x_tenant_id (str):
        body (DocumentBulkUploadManifest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DocumentBulkUploadStatus | Error]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
        x_tenant_id=x_tenant_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: DocumentBulkUploadManifest,
    idempotency_key: str,
    x_tenant_id: str,
) -> DocumentBulkUploadStatus | Error | None:
    """Get document bulk upload status

     Inspect the exact original credential/key/bulk manifest without retransmitting bytes. Current
    destination access is required while reserved; accepted receipts require current access to every
    document. Cleanup status remains observable after destination access is withdrawn. Historical
    batches without this receipt cannot be adopted.

    Args:
        idempotency_key (str):
        x_tenant_id (str):
        body (DocumentBulkUploadManifest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DocumentBulkUploadStatus | Error
    """

    return sync_detailed(
        client=client,
        body=body,
        idempotency_key=idempotency_key,
        x_tenant_id=x_tenant_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: DocumentBulkUploadManifest,
    idempotency_key: str,
    x_tenant_id: str,
) -> Response[DocumentBulkUploadStatus | Error]:
    """Get document bulk upload status

     Inspect the exact original credential/key/bulk manifest without retransmitting bytes. Current
    destination access is required while reserved; accepted receipts require current access to every
    document. Cleanup status remains observable after destination access is withdrawn. Historical
    batches without this receipt cannot be adopted.

    Args:
        idempotency_key (str):
        x_tenant_id (str):
        body (DocumentBulkUploadManifest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DocumentBulkUploadStatus | Error]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
        x_tenant_id=x_tenant_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: DocumentBulkUploadManifest,
    idempotency_key: str,
    x_tenant_id: str,
) -> DocumentBulkUploadStatus | Error | None:
    """Get document bulk upload status

     Inspect the exact original credential/key/bulk manifest without retransmitting bytes. Current
    destination access is required while reserved; accepted receipts require current access to every
    document. Cleanup status remains observable after destination access is withdrawn. Historical
    batches without this receipt cannot be adopted.

    Args:
        idempotency_key (str):
        x_tenant_id (str):
        body (DocumentBulkUploadManifest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DocumentBulkUploadStatus | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            x_tenant_id=x_tenant_id,
        )
    ).parsed
