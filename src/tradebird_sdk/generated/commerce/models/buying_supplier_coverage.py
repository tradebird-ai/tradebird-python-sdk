from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.buying_insight_lane_status_count import BuyingInsightLaneStatusCount


T = TypeVar("T", bound="BuyingSupplierCoverage")


@_attrs_define
class BuyingSupplierCoverage:
    """
    Attributes:
        total_sellers (int):
        contacted_sellers (int):
        waiting_sellers (int):
        replied_sellers (int):
        needs_buyer_sellers (int):
        not_fit_sellers (int):
        drafted_outreach_batches (int):
        running_outreach_batches (int):
        completed_outreach_batches (int):
        lane_status_counts (list[BuyingInsightLaneStatusCount]):
    """

    total_sellers: int
    contacted_sellers: int
    waiting_sellers: int
    replied_sellers: int
    needs_buyer_sellers: int
    not_fit_sellers: int
    drafted_outreach_batches: int
    running_outreach_batches: int
    completed_outreach_batches: int
    lane_status_counts: list[BuyingInsightLaneStatusCount]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        total_sellers = self.total_sellers

        contacted_sellers = self.contacted_sellers

        waiting_sellers = self.waiting_sellers

        replied_sellers = self.replied_sellers

        needs_buyer_sellers = self.needs_buyer_sellers

        not_fit_sellers = self.not_fit_sellers

        drafted_outreach_batches = self.drafted_outreach_batches

        running_outreach_batches = self.running_outreach_batches

        completed_outreach_batches = self.completed_outreach_batches

        lane_status_counts = []
        for lane_status_counts_item_data in self.lane_status_counts:
            lane_status_counts_item = lane_status_counts_item_data.to_dict()
            lane_status_counts.append(lane_status_counts_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "total_sellers": total_sellers,
                "contacted_sellers": contacted_sellers,
                "waiting_sellers": waiting_sellers,
                "replied_sellers": replied_sellers,
                "needs_buyer_sellers": needs_buyer_sellers,
                "not_fit_sellers": not_fit_sellers,
                "drafted_outreach_batches": drafted_outreach_batches,
                "running_outreach_batches": running_outreach_batches,
                "completed_outreach_batches": completed_outreach_batches,
                "lane_status_counts": lane_status_counts,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.buying_insight_lane_status_count import (
            BuyingInsightLaneStatusCount,  # noqa: PLC0415
        )

        d = dict(src_dict)
        total_sellers = d.pop("total_sellers")

        contacted_sellers = d.pop("contacted_sellers")

        waiting_sellers = d.pop("waiting_sellers")

        replied_sellers = d.pop("replied_sellers")

        needs_buyer_sellers = d.pop("needs_buyer_sellers")

        not_fit_sellers = d.pop("not_fit_sellers")

        drafted_outreach_batches = d.pop("drafted_outreach_batches")

        running_outreach_batches = d.pop("running_outreach_batches")

        completed_outreach_batches = d.pop("completed_outreach_batches")

        lane_status_counts = []
        _lane_status_counts = d.pop("lane_status_counts")
        for lane_status_counts_item_data in _lane_status_counts:
            lane_status_counts_item = BuyingInsightLaneStatusCount.from_dict(
                lane_status_counts_item_data
            )

            lane_status_counts.append(lane_status_counts_item)

        buying_supplier_coverage = cls(
            total_sellers=total_sellers,
            contacted_sellers=contacted_sellers,
            waiting_sellers=waiting_sellers,
            replied_sellers=replied_sellers,
            needs_buyer_sellers=needs_buyer_sellers,
            not_fit_sellers=not_fit_sellers,
            drafted_outreach_batches=drafted_outreach_batches,
            running_outreach_batches=running_outreach_batches,
            completed_outreach_batches=completed_outreach_batches,
            lane_status_counts=lane_status_counts,
        )

        buying_supplier_coverage.additional_properties = d
        return buying_supplier_coverage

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
