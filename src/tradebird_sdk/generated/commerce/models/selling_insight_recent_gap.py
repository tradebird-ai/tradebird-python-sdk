from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="SellingInsightRecentGap")


@_attrs_define
class SellingInsightRecentGap:
    """
    Attributes:
        gap_id (UUID):
        session_id (UUID):
        title (str):
        description (str):
        created_at (datetime.datetime):
    """

    gap_id: UUID
    session_id: UUID
    title: str
    description: str
    created_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        gap_id = str(self.gap_id)

        session_id = str(self.session_id)

        title = self.title

        description = self.description

        created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "gap_id": gap_id,
                "session_id": session_id,
                "title": title,
                "description": description,
                "created_at": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        gap_id = UUID(d.pop("gap_id"))

        session_id = UUID(d.pop("session_id"))

        title = d.pop("title")

        description = d.pop("description")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        selling_insight_recent_gap = cls(
            gap_id=gap_id,
            session_id=session_id,
            title=title,
            description=description,
            created_at=created_at,
        )

        selling_insight_recent_gap.additional_properties = d
        return selling_insight_recent_gap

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
