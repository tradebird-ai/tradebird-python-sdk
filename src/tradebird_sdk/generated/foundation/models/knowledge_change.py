from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="KnowledgeChange")


@_attrs_define
class KnowledgeChange:
    """
    Attributes:
        knowledge_id (UUID):
        base_version_id (UUID):
        version_id (UUID): Saved version, or base version for an unsaved preview.
        saved (bool):
        summary (str):
        diff (str):
        truncated (bool):
    """

    knowledge_id: UUID
    base_version_id: UUID
    version_id: UUID
    saved: bool
    summary: str
    diff: str
    truncated: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        knowledge_id = str(self.knowledge_id)

        base_version_id = str(self.base_version_id)

        version_id = str(self.version_id)

        saved = self.saved

        summary = self.summary

        diff = self.diff

        truncated = self.truncated

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "knowledge_id": knowledge_id,
                "base_version_id": base_version_id,
                "version_id": version_id,
                "saved": saved,
                "summary": summary,
                "diff": diff,
                "truncated": truncated,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        knowledge_id = UUID(d.pop("knowledge_id"))

        base_version_id = UUID(d.pop("base_version_id"))

        version_id = UUID(d.pop("version_id"))

        saved = d.pop("saved")

        summary = d.pop("summary")

        diff = d.pop("diff")

        truncated = d.pop("truncated")

        knowledge_change = cls(
            knowledge_id=knowledge_id,
            base_version_id=base_version_id,
            version_id=version_id,
            saved=saved,
            summary=summary,
            diff=diff,
            truncated=truncated,
        )

        knowledge_change.additional_properties = d
        return knowledge_change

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
