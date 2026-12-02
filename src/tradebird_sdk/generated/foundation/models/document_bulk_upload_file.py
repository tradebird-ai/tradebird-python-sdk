from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="DocumentBulkUploadFile")


@_attrs_define
class DocumentBulkUploadFile:
    """
    Attributes:
        filename (str):
        relative_path (str): Relative folder path ending in filename. No absolute paths or dot segments.
        mime_type (str):
        size_bytes (int):
        sha256 (str):
    """

    filename: str
    relative_path: str
    mime_type: str
    size_bytes: int
    sha256: str

    def to_dict(self) -> dict[str, Any]:
        filename = self.filename

        relative_path = self.relative_path

        mime_type = self.mime_type

        size_bytes = self.size_bytes

        sha256 = self.sha256

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "filename": filename,
                "relative_path": relative_path,
                "mime_type": mime_type,
                "size_bytes": size_bytes,
                "sha256": sha256,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        filename = d.pop("filename")

        relative_path = d.pop("relative_path")

        mime_type = d.pop("mime_type")

        size_bytes = d.pop("size_bytes")

        sha256 = d.pop("sha256")

        document_bulk_upload_file = cls(
            filename=filename,
            relative_path=relative_path,
            mime_type=mime_type,
            size_bytes=size_bytes,
            sha256=sha256,
        )

        return document_bulk_upload_file
