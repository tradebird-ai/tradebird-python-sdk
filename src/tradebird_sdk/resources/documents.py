from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from hashlib import sha256
from io import BytesIO
from uuid import UUID

from .._transport import acall, call
from ..generated.foundation.api.default import (
    browse_documents,
    cancel_document_bulk_upload,
    cancel_document_upload,
    create_document_record,
    delete_document_record,
    download_workspace_document,
    get_document_bulk_upload_status,
    get_document_processing,
    get_document_record,
    get_document_upload_status,
    prepare_document_analysis,
    read_document_content,
    retry_document_processing,
    update_document_record,
    upload_workspace_document,
    upload_workspace_documents_bulk,
)
from ..generated.foundation.client import Client as TransportClient
from ..generated.foundation.models.create_document_request import CreateDocumentRequest
from ..generated.foundation.models.document import Document
from ..generated.foundation.models.document_analysis_material import DocumentAnalysisMaterial
from ..generated.foundation.models.document_analysis_request import DocumentAnalysisRequest
from ..generated.foundation.models.document_bulk_upload_file import DocumentBulkUploadFile
from ..generated.foundation.models.document_bulk_upload_manifest import DocumentBulkUploadManifest
from ..generated.foundation.models.document_bulk_upload_response import DocumentBulkUploadResponse
from ..generated.foundation.models.document_bulk_upload_status import DocumentBulkUploadStatus
from ..generated.foundation.models.document_catalogue import DocumentCatalogue
from ..generated.foundation.models.document_content_query import DocumentContentQuery
from ..generated.foundation.models.document_deletion import DocumentDeletion
from ..generated.foundation.models.document_excerpt import DocumentExcerpt
from ..generated.foundation.models.document_query import DocumentQuery
from ..generated.foundation.models.document_upload_manifest import DocumentUploadManifest
from ..generated.foundation.models.document_upload_options import DocumentUploadOptions
from ..generated.foundation.models.document_upload_response import DocumentUploadResponse
from ..generated.foundation.models.document_upload_status import DocumentUploadStatus
from ..generated.foundation.models.ingestion_job import IngestionJob
from ..generated.foundation.models.update_document_request import UpdateDocumentRequest
from ..generated.foundation.models.upload_workspace_document_body import UploadWorkspaceDocumentBody
from ..generated.foundation.models.upload_workspace_documents_bulk_body import (
    UploadWorkspaceDocumentsBulkBody,
)
from ..generated.foundation.types import File


@dataclass(frozen=True, slots=True)
class DocumentUpload:
    """One bulk file. Relative paths preserve folders beneath the destination."""

    filename: str
    content: bytes
    mime_type: str
    relative_path: str | None = None


def bulk_upload_manifest(
    files: Sequence[DocumentUpload], configuration: DocumentUploadOptions, *, batch_name: str | None = None
) -> DocumentBulkUploadManifest:
    """Retain this manifest and the request key for status or cancellation."""
    if not 1 <= len(files) <= 500:
        raise ValueError("A bulk upload requires 1 to 500 files")
    if any(not item.content or len(item.content) > 100 << 20 for item in files) or sum(len(item.content) for item in files) > 1 << 30:
        raise ValueError("Bulk files must fit 100 MiB each and 1 GiB total")
    result = DocumentBulkUploadManifest(
        options=configuration,
        files=[DocumentBulkUploadFile(filename=item.filename, relative_path=item.relative_path if item.relative_path is not None else item.filename, mime_type=item.mime_type, size_bytes=len(item.content), sha256=sha256(item.content).hexdigest()) for item in files],
    )
    if batch_name is not None:
        result.batch_name = batch_name
    return result


class Documents:
    def analysis_material(
        self, id: UUID, configuration: DocumentAnalysisRequest
    ) -> DocumentAnalysisMaterial:
        """Read authorized data for your model; does not run code or call a model."""
        return call(
            lambda: prepare_document_analysis.sync_detailed(
                id=id, client=self._client, x_tenant_id="", body=configuration
            ),
            DocumentAnalysisMaterial,
            retry=True,
        )

    def __init__(self, client: TransportClient) -> None:
        self._client = client

    def browse(self, configuration: DocumentQuery) -> DocumentCatalogue:
        """List permitted documents and processing states."""
        return call(
            lambda: browse_documents.sync_detailed(
                client=self._client, x_tenant_id="", body=configuration
            ),
            DocumentCatalogue,
            retry=True,
        )

    def get(self, id: UUID) -> Document:
        """Read permitted document metadata."""
        return call(
            lambda: get_document_record.sync_detailed(client=self._client, x_tenant_id="", id=id),
            Document,
            retry=True,
        )

    def content(self, id: UUID, configuration: DocumentContentQuery) -> DocumentExcerpt:
        """Read extracted document text in bounded pages. Inspect truncation and processing status."""
        return call(
            lambda: read_document_content.sync_detailed(
                client=self._client, x_tenant_id="", id=id, body=configuration
            ),
            DocumentExcerpt,
            retry=True,
        )

    def create(self, configuration: CreateDocumentRequest, *, request_key: str) -> Document:
        """Create a record for an already uploaded file you own. Upload new bytes first; arbitrary URLs are not accepted."""
        return call(
            lambda: create_document_record.sync_detailed(
                client=self._client, x_tenant_id="", body=configuration, idempotency_key=request_key
            ),
            Document,
            retry=True,
        )

    def update(
        self, id: UUID, configuration: UpdateDocumentRequest, *, request_key: str
    ) -> Document:
        """Update document metadata. Processing status is managed by workers."""
        return call(
            lambda: update_document_record.sync_detailed(
                client=self._client,
                x_tenant_id="",
                id=id,
                body=configuration,
                idempotency_key=request_key,
            ),
            Document,
            retry=True,
        )

    def delete(self, id: UUID, *, request_key: str) -> DocumentDeletion:
        """Delete an authorized document record; dependent knowledge must be removed first."""
        return call(
            lambda: delete_document_record.sync_detailed(
                client=self._client, x_tenant_id="", id=id, idempotency_key=request_key
            ),
            DocumentDeletion,
            retry=True,
        )

    def upload(
        self,
        filename: str,
        content: bytes,
        mime_type: str,
        configuration: DocumentUploadOptions,
        *,
        request_key: str,
    ) -> DocumentUploadResponse:
        """Upload a file and queue processing. Retry identical bytes with the same key."""
        return call(
            lambda: upload_workspace_document.sync_detailed(
                client=self._client,
                x_tenant_id="",
                idempotency_key=request_key,
                body=UploadWorkspaceDocumentBody(
                    file=File(payload=BytesIO(content), file_name=filename, mime_type=mime_type),
                    metadata=configuration,
                ),
            ),
            DocumentUploadResponse,
            retry=True,
        )

    def upload_status(
        self, manifest: DocumentUploadManifest, *, request_key: str
    ) -> DocumentUploadStatus:
        """Inspect an exact transfer receipt without retransmitting its bytes."""
        return call(
            lambda: get_document_upload_status.sync_detailed(
                client=self._client, x_tenant_id="", body=manifest, idempotency_key=request_key
            ),
            DocumentUploadStatus,
            retry=True,
        )

    def cancel_upload(
        self, manifest: DocumentUploadManifest, *, request_key: str
    ) -> DocumentUploadStatus:
        """Cancel an unadmitted upload; poll upload_status until cleanup completes."""
        return call(
            lambda: cancel_document_upload.sync_detailed(
                client=self._client, x_tenant_id="", body=manifest, idempotency_key=request_key
            ),
            DocumentUploadStatus,
            retry=True,
        )

    def upload_bulk(
        self, files: Sequence[DocumentUpload], configuration: DocumentUploadOptions, *, request_key: str, batch_name: str | None = None
    ) -> DocumentBulkUploadResponse:
        """Atomically admit every file; reuse the key and identical files after uncertainty."""
        manifest = bulk_upload_manifest(files, configuration, batch_name=batch_name)
        return call(
            lambda: upload_workspace_documents_bulk.sync_detailed(
                client=self._client, x_tenant_id="", idempotency_key=request_key,
                body=UploadWorkspaceDocumentsBulkBody(metadata=manifest, files=[File(payload=BytesIO(item.content), file_name=item.filename, mime_type=item.mime_type) for item in files]),
            ), DocumentBulkUploadResponse, retry=True,
        )

    def bulk_upload_status(
        self, manifest: DocumentBulkUploadManifest, *, request_key: str
    ) -> DocumentBulkUploadStatus:
        """Inspect the original bulk transfer without retransmitting its files."""
        return call(
            lambda: get_document_bulk_upload_status.sync_detailed(client=self._client, x_tenant_id="", body=manifest, idempotency_key=request_key),
            DocumentBulkUploadStatus, retry=True,
        )

    def cancel_bulk_upload(
        self, manifest: DocumentBulkUploadManifest, *, request_key: str
    ) -> DocumentBulkUploadStatus:
        """Stop unadmitted files; poll bulk_upload_status for completed cleanup."""
        return call(
            lambda: cancel_document_bulk_upload.sync_detailed(client=self._client, x_tenant_id="", body=manifest, idempotency_key=request_key),
            DocumentBulkUploadStatus, retry=True,
        )

    def processing(self, id: UUID) -> IngestionJob:
        return call(
            lambda: get_document_processing.sync_detailed(
                client=self._client, x_tenant_id="", id=id
            ),
            IngestionJob,
            retry=True,
        )

    def retry_processing(self, id: UUID, *, request_key: str) -> IngestionJob:
        return call(
            lambda: retry_document_processing.sync_detailed(
                client=self._client, x_tenant_id="", id=id, idempotency_key=request_key
            ),
            IngestionJob,
            retry=True,
        )

    def download(self, id: UUID) -> bytes:
        file = call(
            lambda: download_workspace_document.sync_detailed(
                client=self._client, x_tenant_id="", id=id
            ),
            File,
            retry=True,
        )
        return file.payload.read()


class AsyncDocuments:
    async def analysis_material(
        self, id: UUID, configuration: DocumentAnalysisRequest
    ) -> DocumentAnalysisMaterial:
        return await acall(
            lambda: prepare_document_analysis.asyncio_detailed(
                id=id, client=self._client, x_tenant_id="", body=configuration
            ),
            DocumentAnalysisMaterial,
            retry=True,
        )

    def __init__(self, client: TransportClient) -> None:
        self._client = client

    async def browse(self, configuration: DocumentQuery) -> DocumentCatalogue:
        """List permitted documents and processing states."""
        return await acall(
            lambda: browse_documents.asyncio_detailed(
                client=self._client, x_tenant_id="", body=configuration
            ),
            DocumentCatalogue,
            retry=True,
        )

    async def get(self, id: UUID) -> Document:
        """Read permitted document metadata."""
        return await acall(
            lambda: get_document_record.asyncio_detailed(
                client=self._client, x_tenant_id="", id=id
            ),
            Document,
            retry=True,
        )

    async def content(self, id: UUID, configuration: DocumentContentQuery) -> DocumentExcerpt:
        """Read extracted document text in bounded pages. Inspect truncation and processing status."""
        return await acall(
            lambda: read_document_content.asyncio_detailed(
                client=self._client, x_tenant_id="", id=id, body=configuration
            ),
            DocumentExcerpt,
            retry=True,
        )

    async def create(self, configuration: CreateDocumentRequest, *, request_key: str) -> Document:
        """Create a record for an already uploaded file you own. Upload new bytes first; arbitrary URLs are not accepted."""
        return await acall(
            lambda: create_document_record.asyncio_detailed(
                client=self._client, x_tenant_id="", body=configuration, idempotency_key=request_key
            ),
            Document,
            retry=True,
        )

    async def update(
        self, id: UUID, configuration: UpdateDocumentRequest, *, request_key: str
    ) -> Document:
        """Update document metadata. Processing status is managed by workers."""
        return await acall(
            lambda: update_document_record.asyncio_detailed(
                client=self._client,
                x_tenant_id="",
                id=id,
                body=configuration,
                idempotency_key=request_key,
            ),
            Document,
            retry=True,
        )

    async def delete(self, id: UUID, *, request_key: str) -> DocumentDeletion:
        """Delete an authorized document record; dependent knowledge must be removed first."""
        return await acall(
            lambda: delete_document_record.asyncio_detailed(
                client=self._client, x_tenant_id="", id=id, idempotency_key=request_key
            ),
            DocumentDeletion,
            retry=True,
        )

    async def upload(
        self,
        filename: str,
        content: bytes,
        mime_type: str,
        configuration: DocumentUploadOptions,
        *,
        request_key: str,
    ) -> DocumentUploadResponse:
        """Upload a file and queue processing. Retry identical bytes with the same key."""
        return await acall(
            lambda: upload_workspace_document.asyncio_detailed(
                client=self._client,
                x_tenant_id="",
                idempotency_key=request_key,
                body=UploadWorkspaceDocumentBody(
                    file=File(payload=BytesIO(content), file_name=filename, mime_type=mime_type),
                    metadata=configuration,
                ),
            ),
            DocumentUploadResponse,
            retry=True,
        )

    async def upload_status(
        self, manifest: DocumentUploadManifest, *, request_key: str
    ) -> DocumentUploadStatus:
        """Inspect an exact transfer receipt without retransmitting its bytes."""
        return await acall(
            lambda: get_document_upload_status.asyncio_detailed(
                client=self._client, x_tenant_id="", body=manifest, idempotency_key=request_key
            ),
            DocumentUploadStatus,
            retry=True,
        )

    async def cancel_upload(
        self, manifest: DocumentUploadManifest, *, request_key: str
    ) -> DocumentUploadStatus:
        """Cancel an unadmitted upload; poll upload_status until cleanup completes."""
        return await acall(
            lambda: cancel_document_upload.asyncio_detailed(
                client=self._client, x_tenant_id="", body=manifest, idempotency_key=request_key
            ),
            DocumentUploadStatus,
            retry=True,
        )

    async def upload_bulk(
        self, files: Sequence[DocumentUpload], configuration: DocumentUploadOptions, *, request_key: str, batch_name: str | None = None
    ) -> DocumentBulkUploadResponse:
        """Atomically admit every file; reuse the key and identical files after uncertainty."""
        manifest = bulk_upload_manifest(files, configuration, batch_name=batch_name)
        return await acall(
            lambda: upload_workspace_documents_bulk.asyncio_detailed(
                client=self._client, x_tenant_id="", idempotency_key=request_key,
                body=UploadWorkspaceDocumentsBulkBody(metadata=manifest, files=[File(payload=BytesIO(item.content), file_name=item.filename, mime_type=item.mime_type) for item in files]),
            ), DocumentBulkUploadResponse, retry=True,
        )

    async def bulk_upload_status(
        self, manifest: DocumentBulkUploadManifest, *, request_key: str
    ) -> DocumentBulkUploadStatus:
        """Inspect the original bulk transfer without retransmitting its files."""
        return await acall(
            lambda: get_document_bulk_upload_status.asyncio_detailed(client=self._client, x_tenant_id="", body=manifest, idempotency_key=request_key),
            DocumentBulkUploadStatus, retry=True,
        )

    async def cancel_bulk_upload(
        self, manifest: DocumentBulkUploadManifest, *, request_key: str
    ) -> DocumentBulkUploadStatus:
        """Stop unadmitted files; poll bulk_upload_status for completed cleanup."""
        return await acall(
            lambda: cancel_document_bulk_upload.asyncio_detailed(client=self._client, x_tenant_id="", body=manifest, idempotency_key=request_key),
            DocumentBulkUploadStatus, retry=True,
        )

    async def processing(self, id: UUID) -> IngestionJob:
        return await acall(
            lambda: get_document_processing.asyncio_detailed(
                client=self._client, x_tenant_id="", id=id
            ),
            IngestionJob,
            retry=True,
        )

    async def retry_processing(self, id: UUID, *, request_key: str) -> IngestionJob:
        return await acall(
            lambda: retry_document_processing.asyncio_detailed(
                client=self._client, x_tenant_id="", id=id, idempotency_key=request_key
            ),
            IngestionJob,
            retry=True,
        )

    async def download(self, id: UUID) -> bytes:
        file = await acall(
            lambda: download_workspace_document.asyncio_detailed(
                client=self._client, x_tenant_id="", id=id
            ),
            File,
            retry=True,
        )
        return file.payload.read()
