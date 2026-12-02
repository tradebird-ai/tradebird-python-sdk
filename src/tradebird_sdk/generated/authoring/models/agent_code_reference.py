from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.agent_code_reference_kind import AgentCodeReferenceKind
from ..types import UNSET, Unset

T = TypeVar("T", bound="AgentCodeReference")


@_attrs_define
class AgentCodeReference:
    """Standard references Tradebird-maintained execution. Custom requires both an artifact_id verified by the hosting
    adapter and an entrypoint from that immutable manifest.

        Attributes:
            kind (AgentCodeReferenceKind):
            runtime_version (str | Unset):
            artifact_id (UUID | Unset):
            entrypoint (str | Unset):
    """

    kind: AgentCodeReferenceKind
    runtime_version: str | Unset = UNSET
    artifact_id: UUID | Unset = UNSET
    entrypoint: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        runtime_version = self.runtime_version

        artifact_id: str | Unset = UNSET
        if not isinstance(self.artifact_id, Unset):
            artifact_id = str(self.artifact_id)

        entrypoint = self.entrypoint

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
            }
        )
        if runtime_version is not UNSET:
            field_dict["runtime_version"] = runtime_version
        if artifact_id is not UNSET:
            field_dict["artifact_id"] = artifact_id
        if entrypoint is not UNSET:
            field_dict["entrypoint"] = entrypoint

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = AgentCodeReferenceKind(d.pop("kind"))

        runtime_version = d.pop("runtime_version", UNSET)

        _artifact_id = d.pop("artifact_id", UNSET)
        artifact_id: UUID | Unset
        if isinstance(_artifact_id, Unset):
            artifact_id = UNSET
        else:
            artifact_id = UUID(_artifact_id)

        entrypoint = d.pop("entrypoint", UNSET)

        agent_code_reference = cls(
            kind=kind,
            runtime_version=runtime_version,
            artifact_id=artifact_id,
            entrypoint=entrypoint,
        )

        return agent_code_reference
