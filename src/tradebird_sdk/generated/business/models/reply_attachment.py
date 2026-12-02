from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="ReplyAttachment")


@_attrs_define
class ReplyAttachment:
    """
    Attributes:
        document_id (UUID):
        filename (str):
        mime_type (str):
        size_bytes (int):
        version (str):
    """

    document_id: UUID
    filename: str
    mime_type: str
    size_bytes: int
    version: str

    def to_dict(self) -> dict[str, Any]:
        document_id = str(self.document_id)

        filename = self.filename

        mime_type = self.mime_type

        size_bytes = self.size_bytes

        version = self.version

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "document_id": document_id,
                "filename": filename,
                "mime_type": mime_type,
                "size_bytes": size_bytes,
                "version": version,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        document_id = UUID(d.pop("document_id"))

        filename = d.pop("filename")

        mime_type = d.pop("mime_type")

        size_bytes = d.pop("size_bytes")

        version = d.pop("version")

        reply_attachment = cls(
            document_id=document_id,
            filename=filename,
            mime_type=mime_type,
            size_bytes=size_bytes,
            version=version,
        )

        return reply_attachment
