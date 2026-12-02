from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.knowledge_link_target_type import KnowledgeLinkTargetType
from ..models.knowledge_relationship import KnowledgeRelationship
from ..types import UNSET, Unset

T = TypeVar("T", bound="KnowledgeScope")


@_attrs_define
class KnowledgeScope:
    """
    Attributes:
        type_ (KnowledgeLinkTargetType):
        id (UUID):
        relationship (KnowledgeRelationship | Unset):
    """

    type_: KnowledgeLinkTargetType
    id: UUID
    relationship: KnowledgeRelationship | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        id = str(self.id)

        relationship: str | Unset = UNSET
        if not isinstance(self.relationship, Unset):
            relationship = self.relationship.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "id": id,
            }
        )
        if relationship is not UNSET:
            field_dict["relationship"] = relationship

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = KnowledgeLinkTargetType(d.pop("type"))

        id = UUID(d.pop("id"))

        _relationship = d.pop("relationship", UNSET)
        relationship: KnowledgeRelationship | Unset
        if isinstance(_relationship, Unset):
            relationship = UNSET
        else:
            relationship = KnowledgeRelationship(_relationship)

        knowledge_scope = cls(
            type_=type_,
            id=id,
            relationship=relationship,
        )

        knowledge_scope.additional_properties = d
        return knowledge_scope

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
