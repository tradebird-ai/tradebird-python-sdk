from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="KnowledgeVersionSummary")


@_attrs_define
class KnowledgeVersionSummary:
    """
    Attributes:
        version_id (UUID):
        version_number (int):
        created_at (datetime.datetime):
        change_summary (str):
    """

    version_id: UUID
    version_number: int
    created_at: datetime.datetime
    change_summary: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        version_id = str(self.version_id)

        version_number = self.version_number

        created_at = self.created_at.isoformat()

        change_summary = self.change_summary

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "version_id": version_id,
                "version_number": version_number,
                "created_at": created_at,
                "change_summary": change_summary,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        version_id = UUID(d.pop("version_id"))

        version_number = d.pop("version_number")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        change_summary = d.pop("change_summary")

        knowledge_version_summary = cls(
            version_id=version_id,
            version_number=version_number,
            created_at=created_at,
            change_summary=change_summary,
        )

        knowledge_version_summary.additional_properties = d
        return knowledge_version_summary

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
