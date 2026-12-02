from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="ConnectionBinding")


@_attrs_define
class ConnectionBinding:
    """
    Attributes:
        agent_id (UUID):
        requirement (str):
        connection_id (UUID):
    """

    agent_id: UUID
    requirement: str
    connection_id: UUID

    def to_dict(self) -> dict[str, Any]:
        agent_id = str(self.agent_id)

        requirement = self.requirement

        connection_id = str(self.connection_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "agent_id": agent_id,
                "requirement": requirement,
                "connection_id": connection_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        agent_id = UUID(d.pop("agent_id"))

        requirement = d.pop("requirement")

        connection_id = UUID(d.pop("connection_id"))

        connection_binding = cls(
            agent_id=agent_id,
            requirement=requirement,
            connection_id=connection_id,
        )

        return connection_binding
