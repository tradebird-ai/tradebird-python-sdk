from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.document_bulk_upload_status_phase import DocumentBulkUploadStatusPhase
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.document_bulk_upload_response import DocumentBulkUploadResponse
    from ..models.document_upload_status import DocumentUploadStatus


T = TypeVar("T", bound="DocumentBulkUploadStatus")


@_attrs_define
class DocumentBulkUploadStatus:
    """
    Attributes:
        id (UUID):
        phase (DocumentBulkUploadStatusPhase):
        files (list[DocumentUploadStatus]):
        expires_at (datetime.datetime | Unset):
        upload (DocumentBulkUploadResponse | Unset):
    """

    id: UUID
    phase: DocumentBulkUploadStatusPhase
    files: list[DocumentUploadStatus]
    expires_at: datetime.datetime | Unset = UNSET
    upload: DocumentBulkUploadResponse | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        phase = self.phase.value

        files = []
        for files_item_data in self.files:
            files_item = files_item_data.to_dict()
            files.append(files_item)

        expires_at: str | Unset = UNSET
        if not isinstance(self.expires_at, Unset):
            expires_at = self.expires_at.isoformat()

        upload: dict[str, Any] | Unset = UNSET
        if not isinstance(self.upload, Unset):
            upload = self.upload.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "phase": phase,
                "files": files,
            }
        )
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at
        if upload is not UNSET:
            field_dict["upload"] = upload

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.document_bulk_upload_response import (
            DocumentBulkUploadResponse,  # noqa: PLC0415
        )
        from ..models.document_upload_status import DocumentUploadStatus  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        phase = DocumentBulkUploadStatusPhase(d.pop("phase"))

        files = []
        _files = d.pop("files")
        for files_item_data in _files:
            files_item = DocumentUploadStatus.from_dict(files_item_data)

            files.append(files_item)

        _expires_at = d.pop("expires_at", UNSET)
        expires_at: datetime.datetime | Unset
        if isinstance(_expires_at, Unset):
            expires_at = UNSET
        else:
            expires_at = datetime.datetime.fromisoformat(_expires_at)

        _upload = d.pop("upload", UNSET)
        upload: DocumentBulkUploadResponse | Unset
        if isinstance(_upload, Unset):
            upload = UNSET
        else:
            upload = DocumentBulkUploadResponse.from_dict(_upload)

        document_bulk_upload_status = cls(
            id=id,
            phase=phase,
            files=files,
            expires_at=expires_at,
            upload=upload,
        )

        return document_bulk_upload_status
