from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="RunnerEnrollment")


@_attrs_define
class RunnerEnrollment:
    """
    Attributes:
        name (str):
        agent_ids (list[UUID]):
        expires_at (datetime.datetime):
    """

    name: str
    agent_ids: list[UUID]
    expires_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        agent_ids = []
        for agent_ids_item_data in self.agent_ids:
            agent_ids_item = str(agent_ids_item_data)
            agent_ids.append(agent_ids_item)

        expires_at = self.expires_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "agent_ids": agent_ids,
                "expires_at": expires_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        agent_ids = []
        _agent_ids = d.pop("agent_ids")
        for agent_ids_item_data in _agent_ids:
            agent_ids_item = UUID(agent_ids_item_data)

            agent_ids.append(agent_ids_item)

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        runner_enrollment = cls(
            name=name,
            agent_ids=agent_ids,
            expires_at=expires_at,
        )

        return runner_enrollment
