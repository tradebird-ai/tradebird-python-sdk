from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="AgentActivationBinding")


@_attrs_define
class AgentActivationBinding:
    """Explicit company account selected for this revision. Personal requirements are resolved separately for each
    requester.

        Attributes:
            requirement (str):
            connection_id (UUID):
    """

    requirement: str
    connection_id: UUID

    def to_dict(self) -> dict[str, Any]:
        requirement = self.requirement

        connection_id = str(self.connection_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "requirement": requirement,
                "connection_id": connection_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        requirement = d.pop("requirement")

        connection_id = UUID(d.pop("connection_id"))

        agent_activation_binding = cls(
            requirement=requirement,
            connection_id=connection_id,
        )

        return agent_activation_binding
