from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.network_feedback_group import NetworkFeedbackGroup
    from ..models.network_feedback_insight import NetworkFeedbackInsight


T = TypeVar("T", bound="NetworkFeedbackSummary")


@_attrs_define
class NetworkFeedbackSummary:
    """
    Attributes:
        groups (list[NetworkFeedbackGroup]):
        insights (list[NetworkFeedbackInsight]):
    """

    groups: list[NetworkFeedbackGroup]
    insights: list[NetworkFeedbackInsight]

    def to_dict(self) -> dict[str, Any]:
        groups = []
        for groups_item_data in self.groups:
            groups_item = groups_item_data.to_dict()
            groups.append(groups_item)

        insights = []
        for insights_item_data in self.insights:
            insights_item = insights_item_data.to_dict()
            insights.append(insights_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "groups": groups,
                "insights": insights,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.network_feedback_group import NetworkFeedbackGroup  # noqa: PLC0415
        from ..models.network_feedback_insight import NetworkFeedbackInsight  # noqa: PLC0415

        d = dict(src_dict)
        groups = []
        _groups = d.pop("groups")
        for groups_item_data in _groups:
            groups_item = NetworkFeedbackGroup.from_dict(groups_item_data)

            groups.append(groups_item)

        insights = []
        _insights = d.pop("insights")
        for insights_item_data in _insights:
            insights_item = NetworkFeedbackInsight.from_dict(insights_item_data)

            insights.append(insights_item)

        network_feedback_summary = cls(
            groups=groups,
            insights=insights,
        )

        return network_feedback_summary
