from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="WorkReference")


@_attrs_define
class WorkReference:
    """Pinned work identity. An artifact exists only for custom-code agents.

    Attributes:
        work_id (UUID):
        agent_id (UUID):
        revision_id (UUID):
        artifact_id (UUID | Unset):
    """

    work_id: UUID
    agent_id: UUID
    revision_id: UUID
    artifact_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        work_id = str(self.work_id)

        agent_id = str(self.agent_id)

        revision_id = str(self.revision_id)

        artifact_id: str | Unset = UNSET
        if not isinstance(self.artifact_id, Unset):
            artifact_id = str(self.artifact_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "work_id": work_id,
                "agent_id": agent_id,
                "revision_id": revision_id,
            }
        )
        if artifact_id is not UNSET:
            field_dict["artifact_id"] = artifact_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        work_id = UUID(d.pop("work_id"))

        agent_id = UUID(d.pop("agent_id"))

        revision_id = UUID(d.pop("revision_id"))

        _artifact_id = d.pop("artifact_id", UNSET)
        artifact_id: UUID | Unset
        if isinstance(_artifact_id, Unset):
            artifact_id = UNSET
        else:
            artifact_id = UUID(_artifact_id)

        work_reference = cls(
            work_id=work_id,
            agent_id=agent_id,
            revision_id=revision_id,
            artifact_id=artifact_id,
        )

        return work_reference
