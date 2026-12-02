from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.document_bulk_upload_response import DocumentBulkUploadResponse
from ...models.error import Error
from ...models.upload_workspace_documents_bulk_body import UploadWorkspaceDocumentsBulkBody
from ...types import Response


def _get_kwargs(
    *,
    body: UploadWorkspaceDocumentsBulkBody,
    idempotency_key: str,
    x_tenant_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    headers["X-Tenant-Id"] = x_tenant_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/document-uploads/bulk",
    }

    _kwargs["files"] = body.to_multipart()

    headers["Content-Type"] = "multipart/form-data; boundary=+++"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DocumentBulkUploadResponse | Error:
    if response.status_code == 200:
        response_200 = DocumentBulkUploadResponse.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[DocumentBulkUploadResponse | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: UploadWorkspaceDocumentsBulkBody,
    idempotency_key: str,
    x_tenant_id: str,
) -> Response[DocumentBulkUploadResponse | Error]:
    """Upload a batch of workspace documents

     Atomically admit up to 500 files and 1 GiB total. Supply files in manifest order with the exact
    basename, relative path, normalized MIME, size and lowercase SHA-256. Every file must pass
    validation before reservation. Requires knowledge:write and current destination access. Company keys
    select an existing managed folder. Retries with identical manifest, bytes and request key reuse the
    batch and per-file reservations; admission commits all documents together. An ambiguous transfer
    retains its reservations for status/retry/cancellation. Processing continues asynchronously after
    admission.

    Args:
        idempotency_key (str):
        x_tenant_id (str):
        body (UploadWorkspaceDocumentsBulkBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DocumentBulkUploadResponse | Error]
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
    body: UploadWorkspaceDocumentsBulkBody,
    idempotency_key: str,
    x_tenant_id: str,
) -> DocumentBulkUploadResponse | Error | None:
    """Upload a batch of workspace documents

     Atomically admit up to 500 files and 1 GiB total. Supply files in manifest order with the exact
    basename, relative path, normalized MIME, size and lowercase SHA-256. Every file must pass
    validation before reservation. Requires knowledge:write and current destination access. Company keys
    select an existing managed folder. Retries with identical manifest, bytes and request key reuse the
    batch and per-file reservations; admission commits all documents together. An ambiguous transfer
    retains its reservations for status/retry/cancellation. Processing continues asynchronously after
    admission.

    Args:
        idempotency_key (str):
        x_tenant_id (str):
        body (UploadWorkspaceDocumentsBulkBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DocumentBulkUploadResponse | Error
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
    body: UploadWorkspaceDocumentsBulkBody,
    idempotency_key: str,
    x_tenant_id: str,
) -> Response[DocumentBulkUploadResponse | Error]:
    """Upload a batch of workspace documents

     Atomically admit up to 500 files and 1 GiB total. Supply files in manifest order with the exact
    basename, relative path, normalized MIME, size and lowercase SHA-256. Every file must pass
    validation before reservation. Requires knowledge:write and current destination access. Company keys
    select an existing managed folder. Retries with identical manifest, bytes and request key reuse the
    batch and per-file reservations; admission commits all documents together. An ambiguous transfer
    retains its reservations for status/retry/cancellation. Processing continues asynchronously after
    admission.

    Args:
        idempotency_key (str):
        x_tenant_id (str):
        body (UploadWorkspaceDocumentsBulkBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DocumentBulkUploadResponse | Error]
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
    body: UploadWorkspaceDocumentsBulkBody,
    idempotency_key: str,
    x_tenant_id: str,
) -> DocumentBulkUploadResponse | Error | None:
    """Upload a batch of workspace documents

     Atomically admit up to 500 files and 1 GiB total. Supply files in manifest order with the exact
    basename, relative path, normalized MIME, size and lowercase SHA-256. Every file must pass
    validation before reservation. Requires knowledge:write and current destination access. Company keys
    select an existing managed folder. Retries with identical manifest, bytes and request key reuse the
    batch and per-file reservations; admission commits all documents together. An ambiguous transfer
    retains its reservations for status/retry/cancellation. Processing continues asynchronously after
    admission.

    Args:
        idempotency_key (str):
        x_tenant_id (str):
        body (UploadWorkspaceDocumentsBulkBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DocumentBulkUploadResponse | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            x_tenant_id=x_tenant_id,
        )
    ).parsed
