from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.work_setup_handoff_kind import WorkSetupHandoffKind
from ..types import UNSET, Unset

T = TypeVar("T", bound="WorkSetupHandoff")


@_attrs_define
class WorkSetupHandoff:
    """
    Attributes:
        kind (WorkSetupHandoffKind):
        connection_id (UUID | Unset):
        agent_id (UUID | Unset):
        purpose (str | Unset):
    """

    kind: WorkSetupHandoffKind
    connection_id: UUID | Unset = UNSET
    agent_id: UUID | Unset = UNSET
    purpose: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        connection_id: str | Unset = UNSET
        if not isinstance(self.connection_id, Unset):
            connection_id = str(self.connection_id)

        agent_id: str | Unset = UNSET
        if not isinstance(self.agent_id, Unset):
            agent_id = str(self.agent_id)

        purpose = self.purpose

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
            }
        )
        if connection_id is not UNSET:
            field_dict["connection_id"] = connection_id
        if agent_id is not UNSET:
            field_dict["agent_id"] = agent_id
        if purpose is not UNSET:
            field_dict["purpose"] = purpose

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = WorkSetupHandoffKind(d.pop("kind"))

        _connection_id = d.pop("connection_id", UNSET)
        connection_id: UUID | Unset
        if isinstance(_connection_id, Unset):
            connection_id = UNSET
        else:
            connection_id = UUID(_connection_id)

        _agent_id = d.pop("agent_id", UNSET)
        agent_id: UUID | Unset
        if isinstance(_agent_id, Unset):
            agent_id = UNSET
        else:
            agent_id = UUID(_agent_id)

        purpose = d.pop("purpose", UNSET)

        work_setup_handoff = cls(
            kind=kind,
            connection_id=connection_id,
            agent_id=agent_id,
            purpose=purpose,
        )

        return work_setup_handoff
