from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.buying_space_seller_lane_status import BuyingSpaceSellerLaneStatus

T = TypeVar("T", bound="BuyingInsightLaneStatusCount")


@_attrs_define
class BuyingInsightLaneStatusCount:
    """
    Attributes:
        lane_status (BuyingSpaceSellerLaneStatus):
        count (int):
    """

    lane_status: BuyingSpaceSellerLaneStatus
    count: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        lane_status = self.lane_status.value

        count = self.count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "lane_status": lane_status,
                "count": count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        lane_status = BuyingSpaceSellerLaneStatus(d.pop("lane_status"))

        count = d.pop("count")

        buying_insight_lane_status_count = cls(
            lane_status=lane_status,
            count=count,
        )

        buying_insight_lane_status_count.additional_properties = d
        return buying_insight_lane_status_count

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
