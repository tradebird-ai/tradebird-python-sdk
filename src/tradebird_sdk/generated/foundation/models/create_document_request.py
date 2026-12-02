from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.document_type import DocumentType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_document_request_extensions import CreateDocumentRequestExtensions


T = TypeVar("T", bound="CreateDocumentRequest")


@_attrs_define
class CreateDocumentRequest:
    """
    Attributes:
        filename (str):
        mime_type (str):
        size_bytes (int):
        blob_url (str):
        buying_space_id (UUID | Unset): Optionally link the document to a buying space.
        conversation_id (UUID | Unset): Optionally link the document to a conversation.
        document_type (DocumentType | Unset):
        page_count (int | Unset):
        external_id (str | Unset):
        extensions (CreateDocumentRequestExtensions | Unset):
    """

    filename: str
    mime_type: str
    size_bytes: int
    blob_url: str
    buying_space_id: UUID | Unset = UNSET
    conversation_id: UUID | Unset = UNSET
    document_type: DocumentType | Unset = UNSET
    page_count: int | Unset = UNSET
    external_id: str | Unset = UNSET
    extensions: CreateDocumentRequestExtensions | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        filename = self.filename

        mime_type = self.mime_type

        size_bytes = self.size_bytes

        blob_url = self.blob_url

        buying_space_id: str | Unset = UNSET
        if not isinstance(self.buying_space_id, Unset):
            buying_space_id = str(self.buying_space_id)

        conversation_id: str | Unset = UNSET
        if not isinstance(self.conversation_id, Unset):
            conversation_id = str(self.conversation_id)

        document_type: str | Unset = UNSET
        if not isinstance(self.document_type, Unset):
            document_type = self.document_type.value

        page_count = self.page_count

        external_id = self.external_id

        extensions: dict[str, Any] | Unset = UNSET
        if not isinstance(self.extensions, Unset):
            extensions = self.extensions.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "filename": filename,
                "mime_type": mime_type,
                "size_bytes": size_bytes,
                "blob_url": blob_url,
            }
        )
        if buying_space_id is not UNSET:
            field_dict["buying_space_id"] = buying_space_id
        if conversation_id is not UNSET:
            field_dict["conversation_id"] = conversation_id
        if document_type is not UNSET:
            field_dict["document_type"] = document_type
        if page_count is not UNSET:
            field_dict["page_count"] = page_count
        if external_id is not UNSET:
            field_dict["external_id"] = external_id
        if extensions is not UNSET:
            field_dict["extensions"] = extensions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_document_request_extensions import (
            CreateDocumentRequestExtensions,  # noqa: PLC0415
        )

        d = dict(src_dict)
        filename = d.pop("filename")

        mime_type = d.pop("mime_type")

        size_bytes = d.pop("size_bytes")

        blob_url = d.pop("blob_url")

        _buying_space_id = d.pop("buying_space_id", UNSET)
        buying_space_id: UUID | Unset
        if isinstance(_buying_space_id, Unset):
            buying_space_id = UNSET
        else:
            buying_space_id = UUID(_buying_space_id)

        _conversation_id = d.pop("conversation_id", UNSET)
        conversation_id: UUID | Unset
        if isinstance(_conversation_id, Unset):
            conversation_id = UNSET
        else:
            conversation_id = UUID(_conversation_id)

        _document_type = d.pop("document_type", UNSET)
        document_type: DocumentType | Unset
        if isinstance(_document_type, Unset):
            document_type = UNSET
        else:
            document_type = DocumentType(_document_type)

        page_count = d.pop("page_count", UNSET)

        external_id = d.pop("external_id", UNSET)

        _extensions = d.pop("extensions", UNSET)
        extensions: CreateDocumentRequestExtensions | Unset
        if isinstance(_extensions, Unset):
            extensions = UNSET
        else:
            extensions = CreateDocumentRequestExtensions.from_dict(_extensions)

        create_document_request = cls(
            filename=filename,
            mime_type=mime_type,
            size_bytes=size_bytes,
            blob_url=blob_url,
            buying_space_id=buying_space_id,
            conversation_id=conversation_id,
            document_type=document_type,
            page_count=page_count,
            external_id=external_id,
            extensions=extensions,
        )

        create_document_request.additional_properties = d
        return create_document_request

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
