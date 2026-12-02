from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.knowledge_binding_type_1_kind import KnowledgeBindingType1Kind

T = TypeVar("T", bound="KnowledgeBindingType1")


@_attrs_define
class KnowledgeBindingType1:
    """
    Attributes:
        kind (KnowledgeBindingType1Kind):
        knowledge_id (UUID):
        version_id (UUID):
    """

    kind: KnowledgeBindingType1Kind
    knowledge_id: UUID
    version_id: UUID

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        knowledge_id = str(self.knowledge_id)

        version_id = str(self.version_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "knowledge_id": knowledge_id,
                "version_id": version_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = KnowledgeBindingType1Kind(d.pop("kind"))

        knowledge_id = UUID(d.pop("knowledge_id"))

        version_id = UUID(d.pop("version_id"))

        knowledge_binding_type_1 = cls(
            kind=kind,
            knowledge_id=knowledge_id,
            version_id=version_id,
        )

        return knowledge_binding_type_1
