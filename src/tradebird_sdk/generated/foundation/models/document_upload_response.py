from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.document_ingestion_status import DocumentIngestionStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="DocumentUploadResponse")


@_attrs_define
class DocumentUploadResponse:
    """
    Attributes:
        document_id (UUID):
        job_id (UUID):
        filename (str):
        size_bytes (int):
        mime_type (str):
        status (DocumentIngestionStatus):
        knowledge_id (UUID | Unset): Knowledge record created for the uploaded document.
    """

    document_id: UUID
    job_id: UUID
    filename: str
    size_bytes: int
    mime_type: str
    status: DocumentIngestionStatus
    knowledge_id: UUID | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        document_id = str(self.document_id)

        job_id = str(self.job_id)

        filename = self.filename

        size_bytes = self.size_bytes

        mime_type = self.mime_type

        status = self.status.value

        knowledge_id: str | Unset = UNSET
        if not isinstance(self.knowledge_id, Unset):
            knowledge_id = str(self.knowledge_id)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "document_id": document_id,
                "job_id": job_id,
                "filename": filename,
                "size_bytes": size_bytes,
                "mime_type": mime_type,
                "status": status,
            }
        )
        if knowledge_id is not UNSET:
            field_dict["knowledge_id"] = knowledge_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        document_id = UUID(d.pop("document_id"))

        job_id = UUID(d.pop("job_id"))

        filename = d.pop("filename")

        size_bytes = d.pop("size_bytes")

        mime_type = d.pop("mime_type")

        status = DocumentIngestionStatus(d.pop("status"))

        _knowledge_id = d.pop("knowledge_id", UNSET)
        knowledge_id: UUID | Unset
        if isinstance(_knowledge_id, Unset):
            knowledge_id = UNSET
        else:
            knowledge_id = UUID(_knowledge_id)

        document_upload_response = cls(
            document_id=document_id,
            job_id=job_id,
            filename=filename,
            size_bytes=size_bytes,
            mime_type=mime_type,
            status=status,
            knowledge_id=knowledge_id,
        )

        document_upload_response.additional_properties = d
        return document_upload_response

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
