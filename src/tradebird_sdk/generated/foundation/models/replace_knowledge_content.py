from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="ReplaceKnowledgeContent")


@_attrs_define
class ReplaceKnowledgeContent:
    """
    Attributes:
        base_version_id (UUID):
        text (str):
    """

    base_version_id: UUID
    text: str

    def to_dict(self) -> dict[str, Any]:
        base_version_id = str(self.base_version_id)

        text = self.text

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "base_version_id": base_version_id,
                "text": text,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        base_version_id = UUID(d.pop("base_version_id"))

        text = d.pop("text")

        replace_knowledge_content = cls(
            base_version_id=base_version_id,
            text=text,
        )

        return replace_knowledge_content
