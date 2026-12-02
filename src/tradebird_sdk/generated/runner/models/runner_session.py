from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.runner_session_protocol_version import RunnerSessionProtocolVersion

T = TypeVar("T", bound="RunnerSession")


@_attrs_define
class RunnerSession:
    """
    Attributes:
        id (UUID):
        name (str):
        protocol_version (RunnerSessionProtocolVersion):
        agent_ids (list[UUID]):
    """

    id: UUID
    name: str
    protocol_version: RunnerSessionProtocolVersion
    agent_ids: list[UUID]

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        protocol_version = self.protocol_version.value

        agent_ids = []
        for agent_ids_item_data in self.agent_ids:
            agent_ids_item = str(agent_ids_item_data)
            agent_ids.append(agent_ids_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "protocol_version": protocol_version,
                "agent_ids": agent_ids,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        protocol_version = RunnerSessionProtocolVersion(d.pop("protocol_version"))

        agent_ids = []
        _agent_ids = d.pop("agent_ids")
        for agent_ids_item_data in _agent_ids:
            agent_ids_item = UUID(agent_ids_item_data)

            agent_ids.append(agent_ids_item)

        runner_session = cls(
            id=id,
            name=name,
            protocol_version=protocol_version,
            agent_ids=agent_ids,
        )

        return runner_session
