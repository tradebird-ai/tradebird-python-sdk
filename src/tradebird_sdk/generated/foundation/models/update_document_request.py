from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.document_ingestion_status import DocumentIngestionStatus
from ..models.document_type import DocumentType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.update_document_request_extensions import UpdateDocumentRequestExtensions


T = TypeVar("T", bound="UpdateDocumentRequest")


@_attrs_define
class UpdateDocumentRequest:
    """
    Attributes:
        filename (str | Unset):
        document_type (DocumentType | Unset):
        ingestion_status (DocumentIngestionStatus | Unset):
        page_count (int | None | Unset):
        clear_page_count (bool | Unset):
        external_id (None | str | Unset):
        clear_external_id (bool | Unset):
        extensions (UpdateDocumentRequestExtensions | Unset):
    """

    filename: str | Unset = UNSET
    document_type: DocumentType | Unset = UNSET
    ingestion_status: DocumentIngestionStatus | Unset = UNSET
    page_count: int | None | Unset = UNSET
    clear_page_count: bool | Unset = UNSET
    external_id: None | str | Unset = UNSET
    clear_external_id: bool | Unset = UNSET
    extensions: UpdateDocumentRequestExtensions | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        filename = self.filename

        document_type: str | Unset = UNSET
        if not isinstance(self.document_type, Unset):
            document_type = self.document_type.value

        ingestion_status: str | Unset = UNSET
        if not isinstance(self.ingestion_status, Unset):
            ingestion_status = self.ingestion_status.value

        page_count: int | None | Unset
        if isinstance(self.page_count, Unset):
            page_count = UNSET
        else:
            page_count = self.page_count

        clear_page_count = self.clear_page_count

        external_id: None | str | Unset
        if isinstance(self.external_id, Unset):
            external_id = UNSET
        else:
            external_id = self.external_id

        clear_external_id = self.clear_external_id

        extensions: dict[str, Any] | Unset = UNSET
        if not isinstance(self.extensions, Unset):
            extensions = self.extensions.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if filename is not UNSET:
            field_dict["filename"] = filename
        if document_type is not UNSET:
            field_dict["document_type"] = document_type
        if ingestion_status is not UNSET:
            field_dict["ingestion_status"] = ingestion_status
        if page_count is not UNSET:
            field_dict["page_count"] = page_count
        if clear_page_count is not UNSET:
            field_dict["clear_page_count"] = clear_page_count
        if external_id is not UNSET:
            field_dict["external_id"] = external_id
        if clear_external_id is not UNSET:
            field_dict["clear_external_id"] = clear_external_id
        if extensions is not UNSET:
            field_dict["extensions"] = extensions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_document_request_extensions import (
            UpdateDocumentRequestExtensions,  # noqa: PLC0415
        )

        d = dict(src_dict)
        filename = d.pop("filename", UNSET)

        _document_type = d.pop("document_type", UNSET)
        document_type: DocumentType | Unset
        if isinstance(_document_type, Unset):
            document_type = UNSET
        else:
            document_type = DocumentType(_document_type)

        _ingestion_status = d.pop("ingestion_status", UNSET)
        ingestion_status: DocumentIngestionStatus | Unset
        if isinstance(_ingestion_status, Unset):
            ingestion_status = UNSET
        else:
            ingestion_status = DocumentIngestionStatus(_ingestion_status)

        def _parse_page_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        page_count = _parse_page_count(d.pop("page_count", UNSET))

        clear_page_count = d.pop("clear_page_count", UNSET)

        def _parse_external_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        external_id = _parse_external_id(d.pop("external_id", UNSET))

        clear_external_id = d.pop("clear_external_id", UNSET)

        _extensions = d.pop("extensions", UNSET)
        extensions: UpdateDocumentRequestExtensions | Unset
        if isinstance(_extensions, Unset):
            extensions = UNSET
        else:
            extensions = UpdateDocumentRequestExtensions.from_dict(_extensions)

        update_document_request = cls(
            filename=filename,
            document_type=document_type,
            ingestion_status=ingestion_status,
            page_count=page_count,
            clear_page_count=clear_page_count,
            external_id=external_id,
            clear_external_id=clear_external_id,
            extensions=extensions,
        )

        update_document_request.additional_properties = d
        return update_document_request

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
