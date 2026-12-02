from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.agent_training_topic_status import AgentTrainingTopicStatus

T = TypeVar("T", bound="BuyingAgentImprovementTopic")


@_attrs_define
class BuyingAgentImprovementTopic:
    """
    Attributes:
        topic_id (UUID):
        title (str):
        description (str):
        status (AgentTrainingTopicStatus):
        priority (int):
    """

    topic_id: UUID
    title: str
    description: str
    status: AgentTrainingTopicStatus
    priority: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        topic_id = str(self.topic_id)

        title = self.title

        description = self.description

        status = self.status.value

        priority = self.priority

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "topic_id": topic_id,
                "title": title,
                "description": description,
                "status": status,
                "priority": priority,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        topic_id = UUID(d.pop("topic_id"))

        title = d.pop("title")

        description = d.pop("description")

        status = AgentTrainingTopicStatus(d.pop("status"))

        priority = d.pop("priority")

        buying_agent_improvement_topic = cls(
            topic_id=topic_id,
            title=title,
            description=description,
            status=status,
            priority=priority,
        )

        buying_agent_improvement_topic.additional_properties = d
        return buying_agent_improvement_topic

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
