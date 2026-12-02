from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="ReportTeachingObservation")


@_attrs_define
class ReportTeachingObservation:
    """
    Attributes:
        agent_run_id (UUID):
        issue_key (str):
        description (str):
    """

    agent_run_id: UUID
    issue_key: str
    description: str

    def to_dict(self) -> dict[str, Any]:
        agent_run_id = str(self.agent_run_id)

        issue_key = self.issue_key

        description = self.description

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "agent_run_id": agent_run_id,
                "issue_key": issue_key,
                "description": description,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        agent_run_id = UUID(d.pop("agent_run_id"))

        issue_key = d.pop("issue_key")

        description = d.pop("description")

        report_teaching_observation = cls(
            agent_run_id=agent_run_id,
            issue_key=issue_key,
            description=description,
        )

        return report_teaching_observation
