from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.document_ingestion_status import DocumentIngestionStatus

T = TypeVar("T", bound="DocumentExcerpt")


@_attrs_define
class DocumentExcerpt:
    """
    Attributes:
        id (UUID):
        text (str):
        offset (int):
        total_characters (int):
        truncated (bool):
        ingestion_status (DocumentIngestionStatus):
    """

    id: UUID
    text: str
    offset: int
    total_characters: int
    truncated: bool
    ingestion_status: DocumentIngestionStatus
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        text = self.text

        offset = self.offset

        total_characters = self.total_characters

        truncated = self.truncated

        ingestion_status = self.ingestion_status.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "text": text,
                "offset": offset,
                "total_characters": total_characters,
                "truncated": truncated,
                "ingestion_status": ingestion_status,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        text = d.pop("text")

        offset = d.pop("offset")

        total_characters = d.pop("total_characters")

        truncated = d.pop("truncated")

        ingestion_status = DocumentIngestionStatus(d.pop("ingestion_status"))

        document_excerpt = cls(
            id=id,
            text=text,
            offset=offset,
            total_characters=total_characters,
            truncated=truncated,
            ingestion_status=ingestion_status,
        )

        document_excerpt.additional_properties = d
        return document_excerpt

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
