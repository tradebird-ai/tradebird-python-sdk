from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="RunnerWorkClaim")


@_attrs_define
class RunnerWorkClaim:
    """
    Attributes:
        code_id (str):
        agent_id (UUID):
    """

    code_id: str
    agent_id: UUID

    def to_dict(self) -> dict[str, Any]:
        code_id = self.code_id

        agent_id = str(self.agent_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "code_id": code_id,
                "agent_id": agent_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        code_id = d.pop("code_id")

        agent_id = UUID(d.pop("agent_id"))

        runner_work_claim = cls(
            code_id=code_id,
            agent_id=agent_id,
        )

        return runner_work_claim
