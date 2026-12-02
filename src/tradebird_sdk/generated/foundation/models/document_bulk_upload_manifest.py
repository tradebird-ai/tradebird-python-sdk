from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.document_bulk_upload_file import DocumentBulkUploadFile
    from ..models.document_upload_options import DocumentUploadOptions


T = TypeVar("T", bound="DocumentBulkUploadManifest")


@_attrs_define
class DocumentBulkUploadManifest:
    """
    Attributes:
        options (DocumentUploadOptions):
        files (list[DocumentBulkUploadFile]):
        batch_name (str | Unset): Optional child folder for this batch.
    """

    options: DocumentUploadOptions
    files: list[DocumentBulkUploadFile]
    batch_name: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        options = self.options.to_dict()

        files = []
        for files_item_data in self.files:
            files_item = files_item_data.to_dict()
            files.append(files_item)

        batch_name = self.batch_name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "options": options,
                "files": files,
            }
        )
        if batch_name is not UNSET:
            field_dict["batch_name"] = batch_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.document_bulk_upload_file import DocumentBulkUploadFile  # noqa: PLC0415
        from ..models.document_upload_options import DocumentUploadOptions  # noqa: PLC0415

        d = dict(src_dict)
        options = DocumentUploadOptions.from_dict(d.pop("options"))

        files = []
        _files = d.pop("files")
        for files_item_data in _files:
            files_item = DocumentBulkUploadFile.from_dict(files_item_data)

            files.append(files_item)

        batch_name = d.pop("batch_name", UNSET)

        document_bulk_upload_manifest = cls(
            options=options,
            files=files,
            batch_name=batch_name,
        )

        return document_bulk_upload_manifest
