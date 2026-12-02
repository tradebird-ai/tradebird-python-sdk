from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.agent_approval_target_kind import AgentApprovalTargetKind

T = TypeVar("T", bound="AgentApprovalTarget")


@_attrs_define
class AgentApprovalTarget:
    """
    Attributes:
        kind (AgentApprovalTargetKind):
        id (UUID):
    """

    kind: AgentApprovalTargetKind
    id: UUID

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        id = str(self.id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "id": id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = AgentApprovalTargetKind(d.pop("kind"))

        id = UUID(d.pop("id"))

        agent_approval_target = cls(
            kind=kind,
            id=id,
        )

        return agent_approval_target
