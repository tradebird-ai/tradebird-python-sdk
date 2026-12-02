from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.agent_knowledge_result_freshness import AgentKnowledgeResultFreshness

if TYPE_CHECKING:
    from ..models.knowledge_excerpt import KnowledgeExcerpt


T = TypeVar("T", bound="AgentKnowledgeResult")


@_attrs_define
class AgentKnowledgeResult:
    """
    Attributes:
        revision_id (UUID):
        source_id (UUID):
        version_id (UUID):
        freshness (AgentKnowledgeResultFreshness):
        read_at (datetime.datetime):
        text (str):
        truncated (bool):
        excerpts (list[KnowledgeExcerpt]):
    """

    revision_id: UUID
    source_id: UUID
    version_id: UUID
    freshness: AgentKnowledgeResultFreshness
    read_at: datetime.datetime
    text: str
    truncated: bool
    excerpts: list[KnowledgeExcerpt]

    def to_dict(self) -> dict[str, Any]:
        revision_id = str(self.revision_id)

        source_id = str(self.source_id)

        version_id = str(self.version_id)

        freshness = self.freshness.value

        read_at = self.read_at.isoformat()

        text = self.text

        truncated = self.truncated

        excerpts = []
        for excerpts_item_data in self.excerpts:
            excerpts_item = excerpts_item_data.to_dict()
            excerpts.append(excerpts_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "revision_id": revision_id,
                "source_id": source_id,
                "version_id": version_id,
                "freshness": freshness,
                "read_at": read_at,
                "text": text,
                "truncated": truncated,
                "excerpts": excerpts,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.knowledge_excerpt import KnowledgeExcerpt  # noqa: PLC0415

        d = dict(src_dict)
        revision_id = UUID(d.pop("revision_id"))

        source_id = UUID(d.pop("source_id"))

        version_id = UUID(d.pop("version_id"))

        freshness = AgentKnowledgeResultFreshness(d.pop("freshness"))

        read_at = datetime.datetime.fromisoformat(d.pop("read_at"))

        text = d.pop("text")

        truncated = d.pop("truncated")

        excerpts = []
        _excerpts = d.pop("excerpts")
        for excerpts_item_data in _excerpts:
            excerpts_item = KnowledgeExcerpt.from_dict(excerpts_item_data)

            excerpts.append(excerpts_item)

        agent_knowledge_result = cls(
            revision_id=revision_id,
            source_id=source_id,
            version_id=version_id,
            freshness=freshness,
            read_at=read_at,
            text=text,
            truncated=truncated,
            excerpts=excerpts,
        )

        return agent_knowledge_result
