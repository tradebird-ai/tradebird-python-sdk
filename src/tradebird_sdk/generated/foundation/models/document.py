from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.document_ingestion_status import DocumentIngestionStatus
from ..models.document_type import DocumentType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.document_extensions import DocumentExtensions


T = TypeVar("T", bound="Document")


@_attrs_define
class Document:
    """
    Attributes:
        id (UUID):
        filename (str):
        document_type (DocumentType):
        mime_type (str):
        size_bytes (int):
        blob_url (str):
        ingestion_status (DocumentIngestionStatus):
        extensions (DocumentExtensions):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        created_by (None | UUID): Human creator, or null for a company service key.
        page_count (int | None | Unset):
        external_id (None | str | Unset):
        created_by_key_id (UUID | Unset): Company service key that created the document, when applicable.
    """

    id: UUID
    filename: str
    document_type: DocumentType
    mime_type: str
    size_bytes: int
    blob_url: str
    ingestion_status: DocumentIngestionStatus
    extensions: DocumentExtensions
    created_at: datetime.datetime
    updated_at: datetime.datetime
    created_by: None | UUID
    page_count: int | None | Unset = UNSET
    external_id: None | str | Unset = UNSET
    created_by_key_id: UUID | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        filename = self.filename

        document_type = self.document_type.value

        mime_type = self.mime_type

        size_bytes = self.size_bytes

        blob_url = self.blob_url

        ingestion_status = self.ingestion_status.value

        extensions = self.extensions.to_dict()

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        created_by: None | str
        if isinstance(self.created_by, UUID):
            created_by = str(self.created_by)
        else:
            created_by = self.created_by

        page_count: int | None | Unset
        if isinstance(self.page_count, Unset):
            page_count = UNSET
        else:
            page_count = self.page_count

        external_id: None | str | Unset
        if isinstance(self.external_id, Unset):
            external_id = UNSET
        else:
            external_id = self.external_id

        created_by_key_id: str | Unset = UNSET
        if not isinstance(self.created_by_key_id, Unset):
            created_by_key_id = str(self.created_by_key_id)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "filename": filename,
                "document_type": document_type,
                "mime_type": mime_type,
                "size_bytes": size_bytes,
                "blob_url": blob_url,
                "ingestion_status": ingestion_status,
                "extensions": extensions,
                "created_at": created_at,
                "updated_at": updated_at,
                "created_by": created_by,
            }
        )
        if page_count is not UNSET:
            field_dict["page_count"] = page_count
        if external_id is not UNSET:
            field_dict["external_id"] = external_id
        if created_by_key_id is not UNSET:
            field_dict["created_by_key_id"] = created_by_key_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.document_extensions import DocumentExtensions  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        filename = d.pop("filename")

        document_type = DocumentType(d.pop("document_type"))

        mime_type = d.pop("mime_type")

        size_bytes = d.pop("size_bytes")

        blob_url = d.pop("blob_url")

        ingestion_status = DocumentIngestionStatus(d.pop("ingestion_status"))

        extensions = DocumentExtensions.from_dict(d.pop("extensions"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_created_by(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_by_type_0 = UUID(data)

                return created_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        created_by = _parse_created_by(d.pop("created_by"))

        def _parse_page_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        page_count = _parse_page_count(d.pop("page_count", UNSET))

        def _parse_external_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        external_id = _parse_external_id(d.pop("external_id", UNSET))

        _created_by_key_id = d.pop("created_by_key_id", UNSET)
        created_by_key_id: UUID | Unset
        if isinstance(_created_by_key_id, Unset):
            created_by_key_id = UNSET
        else:
            created_by_key_id = UUID(_created_by_key_id)

        document = cls(
            id=id,
            filename=filename,
            document_type=document_type,
            mime_type=mime_type,
            size_bytes=size_bytes,
            blob_url=blob_url,
            ingestion_status=ingestion_status,
            extensions=extensions,
            created_at=created_at,
            updated_at=updated_at,
            created_by=created_by,
            page_count=page_count,
            external_id=external_id,
            created_by_key_id=created_by_key_id,
        )

        document.additional_properties = d
        return document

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
