from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.buying_agent_improvement_topic import BuyingAgentImprovementTopic


T = TypeVar("T", bound="BuyingAgentImprovementInsights")


@_attrs_define
class BuyingAgentImprovementInsights:
    """
    Attributes:
        open_topic_count (int):
        training_opportunity_count (int):
        training_opportunities (list[BuyingAgentImprovementTopic]):
    """

    open_topic_count: int
    training_opportunity_count: int
    training_opportunities: list[BuyingAgentImprovementTopic]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        open_topic_count = self.open_topic_count

        training_opportunity_count = self.training_opportunity_count

        training_opportunities = []
        for training_opportunities_item_data in self.training_opportunities:
            training_opportunities_item = training_opportunities_item_data.to_dict()
            training_opportunities.append(training_opportunities_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "open_topic_count": open_topic_count,
                "training_opportunity_count": training_opportunity_count,
                "training_opportunities": training_opportunities,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.buying_agent_improvement_topic import (
            BuyingAgentImprovementTopic,  # noqa: PLC0415
        )

        d = dict(src_dict)
        open_topic_count = d.pop("open_topic_count")

        training_opportunity_count = d.pop("training_opportunity_count")

        training_opportunities = []
        _training_opportunities = d.pop("training_opportunities")
        for training_opportunities_item_data in _training_opportunities:
            training_opportunities_item = BuyingAgentImprovementTopic.from_dict(
                training_opportunities_item_data
            )

            training_opportunities.append(training_opportunities_item)

        buying_agent_improvement_insights = cls(
            open_topic_count=open_topic_count,
            training_opportunity_count=training_opportunity_count,
            training_opportunities=training_opportunities,
        )

        buying_agent_improvement_insights.additional_properties = d
        return buying_agent_improvement_insights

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
