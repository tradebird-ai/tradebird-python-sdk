from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="TeachingObservation")


@_attrs_define
class TeachingObservation:
    """
    Attributes:
        id (UUID):
        agent_id (UUID):
        agent_run_id (UUID):
        issue_key (str):
        description (str):
        created_at (datetime.datetime):
    """

    id: UUID
    agent_id: UUID
    agent_run_id: UUID
    issue_key: str
    description: str
    created_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        agent_id = str(self.agent_id)

        agent_run_id = str(self.agent_run_id)

        issue_key = self.issue_key

        description = self.description

        created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "agent_id": agent_id,
                "agent_run_id": agent_run_id,
                "issue_key": issue_key,
                "description": description,
                "created_at": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        agent_id = UUID(d.pop("agent_id"))

        agent_run_id = UUID(d.pop("agent_run_id"))

        issue_key = d.pop("issue_key")

        description = d.pop("description")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        teaching_observation = cls(
            id=id,
            agent_id=agent_id,
            agent_run_id=agent_run_id,
            issue_key=issue_key,
            description=description,
            created_at=created_at,
        )

        return teaching_observation
