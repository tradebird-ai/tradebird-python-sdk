from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.document_analysis_material_object import DocumentAnalysisMaterialObject
from ..types import UNSET, Unset

T = TypeVar("T", bound="DocumentAnalysisMaterial")


@_attrs_define
class DocumentAnalysisMaterial:
    """
    Attributes:
        object_ (DocumentAnalysisMaterialObject):
        document_id (UUID):
        filename (str):
        mime_type (str):
        question (str):
        text (str):
        truncated (bool):
        file_base64 (str | Unset): Optional bounded PDF or image for a compatible caller model.
        image_jpeg (str | Unset): Base64 JPEG of the requested page
        page (int | Unset):
        total_pages (int | Unset):
    """

    object_: DocumentAnalysisMaterialObject
    document_id: UUID
    filename: str
    mime_type: str
    question: str
    text: str
    truncated: bool
    file_base64: str | Unset = UNSET
    image_jpeg: str | Unset = UNSET
    page: int | Unset = UNSET
    total_pages: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        document_id = str(self.document_id)

        filename = self.filename

        mime_type = self.mime_type

        question = self.question

        text = self.text

        truncated = self.truncated

        file_base64 = self.file_base64

        image_jpeg = self.image_jpeg

        page = self.page

        total_pages = self.total_pages

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "object": object_,
                "document_id": document_id,
                "filename": filename,
                "mime_type": mime_type,
                "question": question,
                "text": text,
                "truncated": truncated,
            }
        )
        if file_base64 is not UNSET:
            field_dict["file_base64"] = file_base64
        if image_jpeg is not UNSET:
            field_dict["image_jpeg"] = image_jpeg
        if page is not UNSET:
            field_dict["page"] = page
        if total_pages is not UNSET:
            field_dict["total_pages"] = total_pages

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = DocumentAnalysisMaterialObject(d.pop("object"))

        document_id = UUID(d.pop("document_id"))

        filename = d.pop("filename")

        mime_type = d.pop("mime_type")

        question = d.pop("question")

        text = d.pop("text")

        truncated = d.pop("truncated")

        file_base64 = d.pop("file_base64", UNSET)

        image_jpeg = d.pop("image_jpeg", UNSET)

        page = d.pop("page", UNSET)

        total_pages = d.pop("total_pages", UNSET)

        document_analysis_material = cls(
            object_=object_,
            document_id=document_id,
            filename=filename,
            mime_type=mime_type,
            question=question,
            text=text,
            truncated=truncated,
            file_base64=file_base64,
            image_jpeg=image_jpeg,
            page=page,
            total_pages=total_pages,
        )

        return document_analysis_material
