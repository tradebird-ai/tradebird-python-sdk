from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.agent_knowledge_binding_audience import AgentKnowledgeBindingAudience
from ..models.agent_knowledge_binding_mode import AgentKnowledgeBindingMode
from ..types import UNSET, Unset

T = TypeVar("T", bound="AgentKnowledgeBinding")


@_attrs_define
class AgentKnowledgeBinding:
    """
    Attributes:
        key (str):
        source_id (UUID):
        mode (AgentKnowledgeBindingMode):
        audience (AgentKnowledgeBindingAudience | Unset): Private material is available to authorized internal users.
            Buyers may use a source only when its published binding explicitly permits buyer answers. This never publishes
            or indexes the source.
        version_id (UUID | Unset):
    """

    key: str
    source_id: UUID
    mode: AgentKnowledgeBindingMode
    audience: AgentKnowledgeBindingAudience | Unset = UNSET
    version_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        source_id = str(self.source_id)

        mode = self.mode.value

        audience: str | Unset = UNSET
        if not isinstance(self.audience, Unset):
            audience = self.audience.value

        version_id: str | Unset = UNSET
        if not isinstance(self.version_id, Unset):
            version_id = str(self.version_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "key": key,
                "source_id": source_id,
                "mode": mode,
            }
        )
        if audience is not UNSET:
            field_dict["audience"] = audience
        if version_id is not UNSET:
            field_dict["version_id"] = version_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key = d.pop("key")

        source_id = UUID(d.pop("source_id"))

        mode = AgentKnowledgeBindingMode(d.pop("mode"))

        _audience = d.pop("audience", UNSET)
        audience: AgentKnowledgeBindingAudience | Unset
        if isinstance(_audience, Unset):
            audience = UNSET
        else:
            audience = AgentKnowledgeBindingAudience(_audience)

        _version_id = d.pop("version_id", UNSET)
        version_id: UUID | Unset
        if isinstance(_version_id, Unset):
            version_id = UNSET
        else:
            version_id = UUID(_version_id)

        agent_knowledge_binding = cls(
            key=key,
            source_id=source_id,
            mode=mode,
            audience=audience,
            version_id=version_id,
        )

        return agent_knowledge_binding
