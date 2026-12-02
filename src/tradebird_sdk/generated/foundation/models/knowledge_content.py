from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="KnowledgeContent")


@_attrs_define
class KnowledgeContent:
    """
    Attributes:
        knowledge_id (UUID):
        version_id (UUID):
        current_version_id (UUID):
        version_number (int):
        title (str):
        text (str):
        offset (int):
        total_characters (int):
        truncated (bool):
    """

    knowledge_id: UUID
    version_id: UUID
    current_version_id: UUID
    version_number: int
    title: str
    text: str
    offset: int
    total_characters: int
    truncated: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        knowledge_id = str(self.knowledge_id)

        version_id = str(self.version_id)

        current_version_id = str(self.current_version_id)

        version_number = self.version_number

        title = self.title

        text = self.text

        offset = self.offset

        total_characters = self.total_characters

        truncated = self.truncated

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "knowledge_id": knowledge_id,
                "version_id": version_id,
                "current_version_id": current_version_id,
                "version_number": version_number,
                "title": title,
                "text": text,
                "offset": offset,
                "total_characters": total_characters,
                "truncated": truncated,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        knowledge_id = UUID(d.pop("knowledge_id"))

        version_id = UUID(d.pop("version_id"))

        current_version_id = UUID(d.pop("current_version_id"))

        version_number = d.pop("version_number")

        title = d.pop("title")

        text = d.pop("text")

        offset = d.pop("offset")

        total_characters = d.pop("total_characters")

        truncated = d.pop("truncated")

        knowledge_content = cls(
            knowledge_id=knowledge_id,
            version_id=version_id,
            current_version_id=current_version_id,
            version_number=version_number,
            title=title,
            text=text,
            offset=offset,
            total_characters=total_characters,
            truncated=truncated,
        )

        knowledge_content.additional_properties = d
        return knowledge_content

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
