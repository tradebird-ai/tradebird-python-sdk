from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="AuthoringAgent")


@_attrs_define
class AuthoringAgent:
    """
    Attributes:
        agent_id (UUID):
        directory (str):
    """

    agent_id: UUID
    directory: str

    def to_dict(self) -> dict[str, Any]:
        agent_id = str(self.agent_id)

        directory = self.directory

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "agent_id": agent_id,
                "directory": directory,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        agent_id = UUID(d.pop("agent_id"))

        directory = d.pop("directory")

        authoring_agent = cls(
            agent_id=agent_id,
            directory=directory,
        )

        return authoring_agent
