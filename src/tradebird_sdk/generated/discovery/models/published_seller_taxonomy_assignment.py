from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.published_seller_profile_target_type import PublishedSellerProfileTargetType
from ..types import UNSET, Unset

T = TypeVar("T", bound="PublishedSellerTaxonomyAssignment")


@_attrs_define
class PublishedSellerTaxonomyAssignment:
    """
    Attributes:
        id (UUID):
        target_type (PublishedSellerProfileTargetType):
        target_id (UUID):
        concept_id (UUID):
        concept_label (str):
        relationship (str):
        source_kind (str | Unset):
    """

    id: UUID
    target_type: PublishedSellerProfileTargetType
    target_id: UUID
    concept_id: UUID
    concept_label: str
    relationship: str
    source_kind: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        target_type = self.target_type.value

        target_id = str(self.target_id)

        concept_id = str(self.concept_id)

        concept_label = self.concept_label

        relationship = self.relationship

        source_kind = self.source_kind

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "target_type": target_type,
                "target_id": target_id,
                "concept_id": concept_id,
                "concept_label": concept_label,
                "relationship": relationship,
            }
        )
        if source_kind is not UNSET:
            field_dict["source_kind"] = source_kind

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        target_type = PublishedSellerProfileTargetType(d.pop("target_type"))

        target_id = UUID(d.pop("target_id"))

        concept_id = UUID(d.pop("concept_id"))

        concept_label = d.pop("concept_label")

        relationship = d.pop("relationship")

        source_kind = d.pop("source_kind", UNSET)

        published_seller_taxonomy_assignment = cls(
            id=id,
            target_type=target_type,
            target_id=target_id,
            concept_id=concept_id,
            concept_label=concept_label,
            relationship=relationship,
            source_kind=source_kind,
        )

        published_seller_taxonomy_assignment.additional_properties = d
        return published_seller_taxonomy_assignment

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
