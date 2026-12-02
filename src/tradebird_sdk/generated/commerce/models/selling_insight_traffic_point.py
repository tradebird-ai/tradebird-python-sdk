from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="SellingInsightTrafficPoint")


@_attrs_define
class SellingInsightTrafficPoint:
    """
    Attributes:
        day (str): UTC calendar date in YYYY-MM-DD form.
        total_views (int):
        human_web_views (int):
        agent_reads (int):
    """

    day: str
    total_views: int
    human_web_views: int
    agent_reads: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        day = self.day

        total_views = self.total_views

        human_web_views = self.human_web_views

        agent_reads = self.agent_reads

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "day": day,
                "total_views": total_views,
                "human_web_views": human_web_views,
                "agent_reads": agent_reads,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        day = d.pop("day")

        total_views = d.pop("total_views")

        human_web_views = d.pop("human_web_views")

        agent_reads = d.pop("agent_reads")

        selling_insight_traffic_point = cls(
            day=day,
            total_views=total_views,
            human_web_views=human_web_views,
            agent_reads=agent_reads,
        )

        selling_insight_traffic_point.additional_properties = d
        return selling_insight_traffic_point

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
