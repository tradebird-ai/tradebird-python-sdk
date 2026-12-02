from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.document_ingestion_status import DocumentIngestionStatus

T = TypeVar("T", bound="BulkUploadJobInfo")


@_attrs_define
class BulkUploadJobInfo:
    """
    Attributes:
        document_id (UUID):
        job_id (UUID):
        filename (str):
        status (DocumentIngestionStatus):
    """

    document_id: UUID
    job_id: UUID
    filename: str
    status: DocumentIngestionStatus
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        document_id = str(self.document_id)

        job_id = str(self.job_id)

        filename = self.filename

        status = self.status.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "document_id": document_id,
                "job_id": job_id,
                "filename": filename,
                "status": status,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        document_id = UUID(d.pop("document_id"))

        job_id = UUID(d.pop("job_id"))

        filename = d.pop("filename")

        status = DocumentIngestionStatus(d.pop("status"))

        bulk_upload_job_info = cls(
            document_id=document_id,
            job_id=job_id,
            filename=filename,
            status=status,
        )

        bulk_upload_job_info.additional_properties = d
        return bulk_upload_job_info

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
