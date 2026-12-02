from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="WorkCommandReference")


@_attrs_define
class WorkCommandReference:
    """Reference to an existing authorized work command receipt. Does not grant access.

    Attributes:
        agent_run_id (UUID):
        key (str):
    """

    agent_run_id: UUID
    key: str

    def to_dict(self) -> dict[str, Any]:
        agent_run_id = str(self.agent_run_id)

        key = self.key

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "agent_run_id": agent_run_id,
                "key": key,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        agent_run_id = UUID(d.pop("agent_run_id"))

        key = d.pop("key")

        work_command_reference = cls(
            agent_run_id=agent_run_id,
            key=key,
        )

        return work_command_reference
