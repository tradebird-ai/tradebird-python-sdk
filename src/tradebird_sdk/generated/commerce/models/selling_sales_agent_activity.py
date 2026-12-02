from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.selling_insight_recent_gap import SellingInsightRecentGap


T = TypeVar("T", bound="SellingSalesAgentActivity")


@_attrs_define
class SellingSalesAgentActivity:
    """
    Attributes:
        sent_count (int):
        drafted_count (int):
        gap_created_count (int):
        blocked_count (int):
        failed_count (int):
        open_gap_count (int):
        recent_gaps (list[SellingInsightRecentGap]):
    """

    sent_count: int
    drafted_count: int
    gap_created_count: int
    blocked_count: int
    failed_count: int
    open_gap_count: int
    recent_gaps: list[SellingInsightRecentGap]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        sent_count = self.sent_count

        drafted_count = self.drafted_count

        gap_created_count = self.gap_created_count

        blocked_count = self.blocked_count

        failed_count = self.failed_count

        open_gap_count = self.open_gap_count

        recent_gaps = []
        for recent_gaps_item_data in self.recent_gaps:
            recent_gaps_item = recent_gaps_item_data.to_dict()
            recent_gaps.append(recent_gaps_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "sent_count": sent_count,
                "drafted_count": drafted_count,
                "gap_created_count": gap_created_count,
                "blocked_count": blocked_count,
                "failed_count": failed_count,
                "open_gap_count": open_gap_count,
                "recent_gaps": recent_gaps,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.selling_insight_recent_gap import SellingInsightRecentGap  # noqa: PLC0415

        d = dict(src_dict)
        sent_count = d.pop("sent_count")

        drafted_count = d.pop("drafted_count")

        gap_created_count = d.pop("gap_created_count")

        blocked_count = d.pop("blocked_count")

        failed_count = d.pop("failed_count")

        open_gap_count = d.pop("open_gap_count")

        recent_gaps = []
        _recent_gaps = d.pop("recent_gaps")
        for recent_gaps_item_data in _recent_gaps:
            recent_gaps_item = SellingInsightRecentGap.from_dict(recent_gaps_item_data)

            recent_gaps.append(recent_gaps_item)

        selling_sales_agent_activity = cls(
            sent_count=sent_count,
            drafted_count=drafted_count,
            gap_created_count=gap_created_count,
            blocked_count=blocked_count,
            failed_count=failed_count,
            open_gap_count=open_gap_count,
            recent_gaps=recent_gaps,
        )

        selling_sales_agent_activity.additional_properties = d
        return selling_sales_agent_activity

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
