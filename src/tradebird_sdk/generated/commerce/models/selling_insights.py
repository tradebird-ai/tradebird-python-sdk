from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.selling_insights_object import SellingInsightsObject

if TYPE_CHECKING:
    from ..models.insight_attention_item import InsightAttentionItem
    from ..models.insight_range import InsightRange
    from ..models.selling_insight_opportunity import SellingInsightOpportunity
    from ..models.selling_market_signals import SellingMarketSignals
    from ..models.selling_sales_agent_activity import SellingSalesAgentActivity


T = TypeVar("T", bound="SellingInsights")


@_attrs_define
class SellingInsights:
    """
    Attributes:
        object_ (SellingInsightsObject):
        range_ (InsightRange):
        attention (list[InsightAttentionItem]):
        market_signals (SellingMarketSignals):
        sales_agent_activity (SellingSalesAgentActivity):
        latest_opportunities (list[SellingInsightOpportunity]):
    """

    object_: SellingInsightsObject
    range_: InsightRange
    attention: list[InsightAttentionItem]
    market_signals: SellingMarketSignals
    sales_agent_activity: SellingSalesAgentActivity
    latest_opportunities: list[SellingInsightOpportunity]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        range_ = self.range_.to_dict()

        attention = []
        for attention_item_data in self.attention:
            attention_item = attention_item_data.to_dict()
            attention.append(attention_item)

        market_signals = self.market_signals.to_dict()

        sales_agent_activity = self.sales_agent_activity.to_dict()

        latest_opportunities = []
        for latest_opportunities_item_data in self.latest_opportunities:
            latest_opportunities_item = latest_opportunities_item_data.to_dict()
            latest_opportunities.append(latest_opportunities_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "range": range_,
                "attention": attention,
                "market_signals": market_signals,
                "sales_agent_activity": sales_agent_activity,
                "latest_opportunities": latest_opportunities,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.insight_attention_item import InsightAttentionItem  # noqa: PLC0415
        from ..models.insight_range import InsightRange  # noqa: PLC0415
        from ..models.selling_insight_opportunity import SellingInsightOpportunity  # noqa: PLC0415
        from ..models.selling_market_signals import SellingMarketSignals  # noqa: PLC0415
        from ..models.selling_sales_agent_activity import SellingSalesAgentActivity  # noqa: PLC0415

        d = dict(src_dict)
        object_ = SellingInsightsObject(d.pop("object"))

        range_ = InsightRange.from_dict(d.pop("range"))

        attention = []
        _attention = d.pop("attention")
        for attention_item_data in _attention:
            attention_item = InsightAttentionItem.from_dict(attention_item_data)

            attention.append(attention_item)

        market_signals = SellingMarketSignals.from_dict(d.pop("market_signals"))

        sales_agent_activity = SellingSalesAgentActivity.from_dict(d.pop("sales_agent_activity"))

        latest_opportunities = []
        _latest_opportunities = d.pop("latest_opportunities")
        for latest_opportunities_item_data in _latest_opportunities:
            latest_opportunities_item = SellingInsightOpportunity.from_dict(
                latest_opportunities_item_data
            )

            latest_opportunities.append(latest_opportunities_item)

        selling_insights = cls(
            object_=object_,
            range_=range_,
            attention=attention,
            market_signals=market_signals,
            sales_agent_activity=sales_agent_activity,
            latest_opportunities=latest_opportunities,
        )

        selling_insights.additional_properties = d
        return selling_insights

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
