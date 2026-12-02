from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.buying_insights_object import BuyingInsightsObject

if TYPE_CHECKING:
    from ..models.buying_agent_improvement_insights import BuyingAgentImprovementInsights
    from ..models.buying_insight_active_work_item import BuyingInsightActiveWorkItem
    from ..models.buying_supplier_coverage import BuyingSupplierCoverage
    from ..models.insight_attention_item import InsightAttentionItem
    from ..models.insight_range import InsightRange


T = TypeVar("T", bound="BuyingInsights")


@_attrs_define
class BuyingInsights:
    """
    Attributes:
        object_ (BuyingInsightsObject):
        range_ (InsightRange):
        attention (list[InsightAttentionItem]):
        supplier_coverage (BuyingSupplierCoverage):
        active_work (list[BuyingInsightActiveWorkItem]):
        buyer_agent_improvements (BuyingAgentImprovementInsights):
    """

    object_: BuyingInsightsObject
    range_: InsightRange
    attention: list[InsightAttentionItem]
    supplier_coverage: BuyingSupplierCoverage
    active_work: list[BuyingInsightActiveWorkItem]
    buyer_agent_improvements: BuyingAgentImprovementInsights
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        range_ = self.range_.to_dict()

        attention = []
        for attention_item_data in self.attention:
            attention_item = attention_item_data.to_dict()
            attention.append(attention_item)

        supplier_coverage = self.supplier_coverage.to_dict()

        active_work = []
        for active_work_item_data in self.active_work:
            active_work_item = active_work_item_data.to_dict()
            active_work.append(active_work_item)

        buyer_agent_improvements = self.buyer_agent_improvements.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "range": range_,
                "attention": attention,
                "supplier_coverage": supplier_coverage,
                "active_work": active_work,
                "buyer_agent_improvements": buyer_agent_improvements,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.buying_agent_improvement_insights import (
            BuyingAgentImprovementInsights,  # noqa: PLC0415
        )
        from ..models.buying_insight_active_work_item import (
            BuyingInsightActiveWorkItem,  # noqa: PLC0415
        )
        from ..models.buying_supplier_coverage import BuyingSupplierCoverage  # noqa: PLC0415
        from ..models.insight_attention_item import InsightAttentionItem  # noqa: PLC0415
        from ..models.insight_range import InsightRange  # noqa: PLC0415

        d = dict(src_dict)
        object_ = BuyingInsightsObject(d.pop("object"))

        range_ = InsightRange.from_dict(d.pop("range"))

        attention = []
        _attention = d.pop("attention")
        for attention_item_data in _attention:
            attention_item = InsightAttentionItem.from_dict(attention_item_data)

            attention.append(attention_item)

        supplier_coverage = BuyingSupplierCoverage.from_dict(d.pop("supplier_coverage"))

        active_work = []
        _active_work = d.pop("active_work")
        for active_work_item_data in _active_work:
            active_work_item = BuyingInsightActiveWorkItem.from_dict(active_work_item_data)

            active_work.append(active_work_item)

        buyer_agent_improvements = BuyingAgentImprovementInsights.from_dict(
            d.pop("buyer_agent_improvements")
        )

        buying_insights = cls(
            object_=object_,
            range_=range_,
            attention=attention,
            supplier_coverage=supplier_coverage,
            active_work=active_work,
            buyer_agent_improvements=buyer_agent_improvements,
        )

        buying_insights.additional_properties = d
        return buying_insights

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
