from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.agent_code_artifact_execution import AgentCodeArtifactExecution

if TYPE_CHECKING:
    from ..models.code_entry import CodeEntry


T = TypeVar("T", bound="AgentCodeArtifact")


@_attrs_define
class AgentCodeArtifact:
    """
    Attributes:
        id (UUID):
        digest (str):
        execution (AgentCodeArtifactExecution):
        entries (list[CodeEntry]):
    """

    id: UUID
    digest: str
    execution: AgentCodeArtifactExecution
    entries: list[CodeEntry]

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        digest = self.digest

        execution = self.execution.value

        entries = []
        for entries_item_data in self.entries:
            entries_item = entries_item_data.to_dict()
            entries.append(entries_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "digest": digest,
                "execution": execution,
                "entries": entries,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.code_entry import CodeEntry  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        digest = d.pop("digest")

        execution = AgentCodeArtifactExecution(d.pop("execution"))

        entries = []
        _entries = d.pop("entries")
        for entries_item_data in _entries:
            entries_item = CodeEntry.from_dict(entries_item_data)

            entries.append(entries_item)

        agent_code_artifact = cls(
            id=id,
            digest=digest,
            execution=execution,
            entries=entries,
        )

        return agent_code_artifact
