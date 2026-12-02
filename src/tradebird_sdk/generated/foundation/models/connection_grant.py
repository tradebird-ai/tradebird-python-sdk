from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="ConnectionGrant")


@_attrs_define
class ConnectionGrant:
    """
    Attributes:
        agent_id (UUID):
        capabilities (list[str]):
    """

    agent_id: UUID
    capabilities: list[str]

    def to_dict(self) -> dict[str, Any]:
        agent_id = str(self.agent_id)

        capabilities = self.capabilities

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "agent_id": agent_id,
                "capabilities": capabilities,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        agent_id = UUID(d.pop("agent_id"))

        capabilities = cast(list[str], d.pop("capabilities"))

        connection_grant = cls(
            agent_id=agent_id,
            capabilities=capabilities,
        )

        return connection_grant
