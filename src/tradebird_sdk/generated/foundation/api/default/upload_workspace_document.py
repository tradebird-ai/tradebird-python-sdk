from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.document_upload_response import DocumentUploadResponse
from ...models.error import Error
from ...models.upload_workspace_document_body import UploadWorkspaceDocumentBody
from ...types import Response


def _get_kwargs(
    *,
    body: UploadWorkspaceDocumentBody,
    idempotency_key: str,
    x_tenant_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    headers["X-Tenant-Id"] = x_tenant_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/documents/upload",
    }

    _kwargs["files"] = body.to_multipart()

    headers["Content-Type"] = "multipart/form-data; boundary=+++"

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
    *,
    client: AuthenticatedClient | Client,
    body: UploadWorkspaceDocumentBody,
    idempotency_key: str,
    x_tenant_id: str,
) -> Response[DocumentUploadResponse | Error]:
    """Upload a workspace document

     Upload a document and save its returned document ID for reads and processing status. If the response
    is lost, use [Get document upload status](#tag/knowledge-and-files/POST/workspace/document-
    uploads/status) with the original upload manifest and request key to check admission before sending
    the file again.

    Args:
        idempotency_key (str):
        x_tenant_id (str):
        body (UploadWorkspaceDocumentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DocumentUploadResponse | Error]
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
    body: UploadWorkspaceDocumentBody,
    idempotency_key: str,
    x_tenant_id: str,
) -> DocumentUploadResponse | Error | None:
    """Upload a workspace document

     Upload a document and save its returned document ID for reads and processing status. If the response
    is lost, use [Get document upload status](#tag/knowledge-and-files/POST/workspace/document-
    uploads/status) with the original upload manifest and request key to check admission before sending
    the file again.

    Args:
        idempotency_key (str):
        x_tenant_id (str):
        body (UploadWorkspaceDocumentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DocumentUploadResponse | Error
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
    body: UploadWorkspaceDocumentBody,
    idempotency_key: str,
    x_tenant_id: str,
) -> Response[DocumentUploadResponse | Error]:
    """Upload a workspace document

     Upload a document and save its returned document ID for reads and processing status. If the response
    is lost, use [Get document upload status](#tag/knowledge-and-files/POST/workspace/document-
    uploads/status) with the original upload manifest and request key to check admission before sending
    the file again.

    Args:
        idempotency_key (str):
        x_tenant_id (str):
        body (UploadWorkspaceDocumentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DocumentUploadResponse | Error]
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
    body: UploadWorkspaceDocumentBody,
    idempotency_key: str,
    x_tenant_id: str,
) -> DocumentUploadResponse | Error | None:
    """Upload a workspace document

     Upload a document and save its returned document ID for reads and processing status. If the response
    is lost, use [Get document upload status](#tag/knowledge-and-files/POST/workspace/document-
    uploads/status) with the original upload manifest and request key to check admission before sending
    the file again.

    Args:
        idempotency_key (str):
        x_tenant_id (str):
        body (UploadWorkspaceDocumentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DocumentUploadResponse | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            x_tenant_id=x_tenant_id,
        )
    ).parsed
