from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.document_upload_options import DocumentUploadOptions


T = TypeVar("T", bound="DocumentUploadManifest")


@_attrs_define
class DocumentUploadManifest:
    """
    Attributes:
        filename (str):
        mime_type (str):
        sha256 (str): Lowercase SHA-256 of the original file bytes.
        options (DocumentUploadOptions):
    """

    filename: str
    mime_type: str
    sha256: str
    options: DocumentUploadOptions

    def to_dict(self) -> dict[str, Any]:
        filename = self.filename

        mime_type = self.mime_type

        sha256 = self.sha256

        options = self.options.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "filename": filename,
                "mime_type": mime_type,
                "sha256": sha256,
                "options": options,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.document_upload_options import DocumentUploadOptions  # noqa: PLC0415

        d = dict(src_dict)
        filename = d.pop("filename")

        mime_type = d.pop("mime_type")

        sha256 = d.pop("sha256")

        options = DocumentUploadOptions.from_dict(d.pop("options"))

        document_upload_manifest = cls(
            filename=filename,
            mime_type=mime_type,
            sha256=sha256,
            options=options,
        )

        return document_upload_manifest
