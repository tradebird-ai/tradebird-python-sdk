from __future__ import annotations

import json
from collections.abc import Mapping
from io import BytesIO
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from .. import types
from ..types import File

if TYPE_CHECKING:
    from ..models.document_bulk_upload_manifest import DocumentBulkUploadManifest


T = TypeVar("T", bound="UploadWorkspaceDocumentsBulkBody")


@_attrs_define
class UploadWorkspaceDocumentsBulkBody:
    """
    Attributes:
        files (list[File]):
        metadata (DocumentBulkUploadManifest):
    """

    files: list[File]
    metadata: DocumentBulkUploadManifest

    def to_dict(self) -> dict[str, Any]:
        files = []
        for files_item_data in self.files:
            files_item = files_item_data.to_tuple()

            files.append(files_item)

        metadata = self.metadata.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "files": files,
                "metadata": metadata,
            }
        )

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        for files_item_element in self.files:
            files.append(("files", files_item_element.to_tuple()))

        files.append(
            ("metadata", (None, json.dumps(self.metadata.to_dict()).encode(), "application/json"))
        )

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.document_bulk_upload_manifest import (
            DocumentBulkUploadManifest,  # noqa: PLC0415
        )

        d = dict(src_dict)
        files = []
        _files = d.pop("files")
        for files_item_data in _files:
            files_item = File(payload=BytesIO(files_item_data))

            files.append(files_item)

        metadata = DocumentBulkUploadManifest.from_dict(d.pop("metadata"))

        upload_workspace_documents_bulk_body = cls(
            files=files,
            metadata=metadata,
        )

        return upload_workspace_documents_bulk_body
