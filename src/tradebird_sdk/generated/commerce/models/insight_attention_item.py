from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.insight_attention_severity import InsightAttentionSeverity

if TYPE_CHECKING:
    from ..models.insight_target import InsightTarget


T = TypeVar("T", bound="InsightAttentionItem")


@_attrs_define
class InsightAttentionItem:
    """
    Attributes:
        id (str):
        kind (str): Stable machine-readable attention kind.
        title (str):
        description (str):
        severity (InsightAttentionSeverity):
        target (InsightTarget):
        occurred_at (datetime.datetime):
    """

    id: str
    kind: str
    title: str
    description: str
    severity: InsightAttentionSeverity
    target: InsightTarget
    occurred_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        kind = self.kind

        title = self.title

        description = self.description

        severity = self.severity.value

        target = self.target.to_dict()

        occurred_at = self.occurred_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "kind": kind,
                "title": title,
                "description": description,
                "severity": severity,
                "target": target,
                "occurred_at": occurred_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.insight_target import InsightTarget  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        kind = d.pop("kind")

        title = d.pop("title")

        description = d.pop("description")

        severity = InsightAttentionSeverity(d.pop("severity"))

        target = InsightTarget.from_dict(d.pop("target"))

        occurred_at = datetime.datetime.fromisoformat(d.pop("occurred_at"))

        insight_attention_item = cls(
            id=id,
            kind=kind,
            title=title,
            description=description,
            severity=severity,
            target=target,
            occurred_at=occurred_at,
        )

        insight_attention_item.additional_properties = d
        return insight_attention_item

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
