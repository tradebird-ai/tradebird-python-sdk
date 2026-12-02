from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.agent_knowledge_result import AgentKnowledgeResult


T = TypeVar("T", bound="WorkSourceRead")


@_attrs_define
class WorkSourceRead:
    """
    Attributes:
        id (UUID):
        source (AgentKnowledgeResult):
    """

    id: UUID
    source: AgentKnowledgeResult

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        source = self.source.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "source": source,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_knowledge_result import AgentKnowledgeResult  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        source = AgentKnowledgeResult.from_dict(d.pop("source"))

        work_source_read = cls(
            id=id,
            source=source,
        )

        return work_source_read
