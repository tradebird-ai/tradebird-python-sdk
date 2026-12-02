from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.document_upload_manifest import DocumentUploadManifest
from ...models.document_upload_status import DocumentUploadStatus
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    *,
    body: DocumentUploadManifest,
    idempotency_key: str,
    x_tenant_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    headers["X-Tenant-Id"] = x_tenant_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/document-uploads/cancel",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DocumentUploadStatus | Error:
    if response.status_code == 202:
        response_202 = DocumentUploadStatus.from_dict(response.json())

        return response_202

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[DocumentUploadStatus | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: DocumentUploadManifest,
    idempotency_key: str,
    x_tenant_id: str,
) -> Response[DocumentUploadStatus | Error]:
    """Cancel document upload

     Cancel your exact unadmitted upload using its original request key and file manifest. Requires the
    current creating credential and knowledge:write. It cannot cancel an accepted document or another
    credential's reservation. Cleanup runs asynchronously; storage remains reserved until bytes and
    pending blocks are cleared and late writes are fenced. Poll upload status for completion. Unadmitted
    reservations expire after 24 hours. Cancellation does not require continued access to the original
    destination.

    Args:
        idempotency_key (str):
        x_tenant_id (str):
        body (DocumentUploadManifest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DocumentUploadStatus | Error]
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
    body: DocumentUploadManifest,
    idempotency_key: str,
    x_tenant_id: str,
) -> DocumentUploadStatus | Error | None:
    """Cancel document upload

     Cancel your exact unadmitted upload using its original request key and file manifest. Requires the
    current creating credential and knowledge:write. It cannot cancel an accepted document or another
    credential's reservation. Cleanup runs asynchronously; storage remains reserved until bytes and
    pending blocks are cleared and late writes are fenced. Poll upload status for completion. Unadmitted
    reservations expire after 24 hours. Cancellation does not require continued access to the original
    destination.

    Args:
        idempotency_key (str):
        x_tenant_id (str):
        body (DocumentUploadManifest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DocumentUploadStatus | Error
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
    body: DocumentUploadManifest,
    idempotency_key: str,
    x_tenant_id: str,
) -> Response[DocumentUploadStatus | Error]:
    """Cancel document upload

     Cancel your exact unadmitted upload using its original request key and file manifest. Requires the
    current creating credential and knowledge:write. It cannot cancel an accepted document or another
    credential's reservation. Cleanup runs asynchronously; storage remains reserved until bytes and
    pending blocks are cleared and late writes are fenced. Poll upload status for completion. Unadmitted
    reservations expire after 24 hours. Cancellation does not require continued access to the original
    destination.

    Args:
        idempotency_key (str):
        x_tenant_id (str):
        body (DocumentUploadManifest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DocumentUploadStatus | Error]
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
    body: DocumentUploadManifest,
    idempotency_key: str,
    x_tenant_id: str,
) -> DocumentUploadStatus | Error | None:
    """Cancel document upload

     Cancel your exact unadmitted upload using its original request key and file manifest. Requires the
    current creating credential and knowledge:write. It cannot cancel an accepted document or another
    credential's reservation. Cleanup runs asynchronously; storage remains reserved until bytes and
    pending blocks are cleared and late writes are fenced. Poll upload status for completion. Unadmitted
    reservations expire after 24 hours. Cancellation does not require continued access to the original
    destination.

    Args:
        idempotency_key (str):
        x_tenant_id (str):
        body (DocumentUploadManifest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DocumentUploadStatus | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            x_tenant_id=x_tenant_id,
        )
    ).parsed
