from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.document_upload_status_phase import DocumentUploadStatusPhase
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.document_upload_response import DocumentUploadResponse


T = TypeVar("T", bound="DocumentUploadStatus")


@_attrs_define
class DocumentUploadStatus:
    """
    Attributes:
        id (UUID):
        phase (DocumentUploadStatusPhase):
        expires_at (datetime.datetime | Unset): Deadline for admitting the original upload. Cleanup may complete later.
        upload (DocumentUploadResponse | Unset):
    """

    id: UUID
    phase: DocumentUploadStatusPhase
    expires_at: datetime.datetime | Unset = UNSET
    upload: DocumentUploadResponse | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        phase = self.phase.value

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
            }
        )
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at
        if upload is not UNSET:
            field_dict["upload"] = upload

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.document_upload_response import DocumentUploadResponse  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        phase = DocumentUploadStatusPhase(d.pop("phase"))

        _expires_at = d.pop("expires_at", UNSET)
        expires_at: datetime.datetime | Unset
        if isinstance(_expires_at, Unset):
            expires_at = UNSET
        else:
            expires_at = datetime.datetime.fromisoformat(_expires_at)

        _upload = d.pop("upload", UNSET)
        upload: DocumentUploadResponse | Unset
        if isinstance(_upload, Unset):
            upload = UNSET
        else:
            upload = DocumentUploadResponse.from_dict(_upload)

        document_upload_status = cls(
            id=id,
            phase=phase,
            expires_at=expires_at,
            upload=upload,
        )

        return document_upload_status
