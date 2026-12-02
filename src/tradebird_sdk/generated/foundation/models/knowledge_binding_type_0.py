from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.knowledge_binding_type_0_kind import KnowledgeBindingType0Kind

T = TypeVar("T", bound="KnowledgeBindingType0")


@_attrs_define
class KnowledgeBindingType0:
    """
    Attributes:
        kind (KnowledgeBindingType0Kind):
        knowledge_id (UUID):
    """

    kind: KnowledgeBindingType0Kind
    knowledge_id: UUID

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        knowledge_id = str(self.knowledge_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "knowledge_id": knowledge_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = KnowledgeBindingType0Kind(d.pop("kind"))

        knowledge_id = UUID(d.pop("knowledge_id"))

        knowledge_binding_type_0 = cls(
            kind=kind,
            knowledge_id=knowledge_id,
        )

        return knowledge_binding_type_0
