from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.session_layer import SessionLayer
from ..models.session_message_attachment_object import SessionMessageAttachmentObject

T = TypeVar("T", bound="SessionMessageAttachment")


@_attrs_define
class SessionMessageAttachment:
    """
    Attributes:
        object_ (SessionMessageAttachmentObject):
        id (UUID): Session-scoped document attachment ID.
        document_id (UUID): Source document ID owned by the attaching organization.
        org_id (UUID): Organization that attached the file.
        filename (str):
        content_type (str):
        size_bytes (int):
        layer (SessionLayer):
        download_url (str): Session-scoped URL that enforces shared/private visibility before streaming the file.
        created_at (datetime.datetime):
    """

    object_: SessionMessageAttachmentObject
    id: UUID
    document_id: UUID
    org_id: UUID
    filename: str
    content_type: str
    size_bytes: int
    layer: SessionLayer
    download_url: str
    created_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        id = str(self.id)

        document_id = str(self.document_id)

        org_id = str(self.org_id)

        filename = self.filename

        content_type = self.content_type

        size_bytes = self.size_bytes

        layer = self.layer.value

        download_url = self.download_url

        created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "document_id": document_id,
                "org_id": org_id,
                "filename": filename,
                "content_type": content_type,
                "size_bytes": size_bytes,
                "layer": layer,
                "download_url": download_url,
                "created_at": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = SessionMessageAttachmentObject(d.pop("object"))

        id = UUID(d.pop("id"))

        document_id = UUID(d.pop("document_id"))

        org_id = UUID(d.pop("org_id"))

        filename = d.pop("filename")

        content_type = d.pop("content_type")

        size_bytes = d.pop("size_bytes")

        layer = SessionLayer(d.pop("layer"))

        download_url = d.pop("download_url")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        session_message_attachment = cls(
            object_=object_,
            id=id,
            document_id=document_id,
            org_id=org_id,
            filename=filename,
            content_type=content_type,
            size_bytes=size_bytes,
            layer=layer,
            download_url=download_url,
            created_at=created_at,
        )

        session_message_attachment.additional_properties = d
        return session_message_attachment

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
