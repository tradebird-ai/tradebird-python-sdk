from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.seller_profile_target_type import SellerProfileTargetType
from ..models.seller_taxonomy_assignment_object import SellerTaxonomyAssignmentObject
from ..models.seller_taxonomy_assignment_source_kind import SellerTaxonomyAssignmentSourceKind
from ..models.seller_taxonomy_relationship import SellerTaxonomyRelationship

T = TypeVar("T", bound="SellerTaxonomyAssignment")


@_attrs_define
class SellerTaxonomyAssignment:
    """
    Attributes:
        object_ (SellerTaxonomyAssignmentObject):
        id (UUID):
        target_type (SellerProfileTargetType):
        target_id (UUID):
        concept_id (UUID):
        concept_label (str):
        relationship (SellerTaxonomyRelationship):
        source_kind (SellerTaxonomyAssignmentSourceKind):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
    """

    object_: SellerTaxonomyAssignmentObject
    id: UUID
    target_type: SellerProfileTargetType
    target_id: UUID
    concept_id: UUID
    concept_label: str
    relationship: SellerTaxonomyRelationship
    source_kind: SellerTaxonomyAssignmentSourceKind
    created_at: datetime.datetime
    updated_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        id = str(self.id)

        target_type = self.target_type.value

        target_id = str(self.target_id)

        concept_id = str(self.concept_id)

        concept_label = self.concept_label

        relationship = self.relationship.value

        source_kind = self.source_kind.value

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "target_type": target_type,
                "target_id": target_id,
                "concept_id": concept_id,
                "concept_label": concept_label,
                "relationship": relationship,
                "source_kind": source_kind,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = SellerTaxonomyAssignmentObject(d.pop("object"))

        id = UUID(d.pop("id"))

        target_type = SellerProfileTargetType(d.pop("target_type"))

        target_id = UUID(d.pop("target_id"))

        concept_id = UUID(d.pop("concept_id"))

        concept_label = d.pop("concept_label")

        relationship = SellerTaxonomyRelationship(d.pop("relationship"))

        source_kind = SellerTaxonomyAssignmentSourceKind(d.pop("source_kind"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        seller_taxonomy_assignment = cls(
            object_=object_,
            id=id,
            target_type=target_type,
            target_id=target_id,
            concept_id=concept_id,
            concept_label=concept_label,
            relationship=relationship,
            source_kind=source_kind,
            created_at=created_at,
            updated_at=updated_at,
        )

        seller_taxonomy_assignment.additional_properties = d
        return seller_taxonomy_assignment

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
