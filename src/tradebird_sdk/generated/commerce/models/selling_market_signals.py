from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.selling_insight_top_page import SellingInsightTopPage
    from ..models.selling_insight_traffic_point import SellingInsightTrafficPoint


T = TypeVar("T", bound="SellingMarketSignals")


@_attrs_define
class SellingMarketSignals:
    """
    Attributes:
        total_views (int):
        human_web_views (int):
        agent_reads (int):
        traffic_series (list[SellingInsightTrafficPoint]):
        top_pages (list[SellingInsightTopPage]):
    """

    total_views: int
    human_web_views: int
    agent_reads: int
    traffic_series: list[SellingInsightTrafficPoint]
    top_pages: list[SellingInsightTopPage]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        total_views = self.total_views

        human_web_views = self.human_web_views

        agent_reads = self.agent_reads

        traffic_series = []
        for traffic_series_item_data in self.traffic_series:
            traffic_series_item = traffic_series_item_data.to_dict()
            traffic_series.append(traffic_series_item)

        top_pages = []
        for top_pages_item_data in self.top_pages:
            top_pages_item = top_pages_item_data.to_dict()
            top_pages.append(top_pages_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "total_views": total_views,
                "human_web_views": human_web_views,
                "agent_reads": agent_reads,
                "traffic_series": traffic_series,
                "top_pages": top_pages,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.selling_insight_top_page import SellingInsightTopPage  # noqa: PLC0415
        from ..models.selling_insight_traffic_point import (
            SellingInsightTrafficPoint,  # noqa: PLC0415
        )

        d = dict(src_dict)
        total_views = d.pop("total_views")

        human_web_views = d.pop("human_web_views")

        agent_reads = d.pop("agent_reads")

        traffic_series = []
        _traffic_series = d.pop("traffic_series")
        for traffic_series_item_data in _traffic_series:
            traffic_series_item = SellingInsightTrafficPoint.from_dict(traffic_series_item_data)

            traffic_series.append(traffic_series_item)

        top_pages = []
        _top_pages = d.pop("top_pages")
        for top_pages_item_data in _top_pages:
            top_pages_item = SellingInsightTopPage.from_dict(top_pages_item_data)

            top_pages.append(top_pages_item)

        selling_market_signals = cls(
            total_views=total_views,
            human_web_views=human_web_views,
            agent_reads=agent_reads,
            traffic_series=traffic_series,
            top_pages=top_pages,
        )

        selling_market_signals.additional_properties = d
        return selling_market_signals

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
