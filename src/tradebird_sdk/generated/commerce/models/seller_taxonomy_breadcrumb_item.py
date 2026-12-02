from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="SellerTaxonomyBreadcrumbItem")


@_attrs_define
class SellerTaxonomyBreadcrumbItem:
    """
    Attributes:
        concept_id (UUID):
        canonical_name (str):
    """

    concept_id: UUID
    canonical_name: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        concept_id = str(self.concept_id)

        canonical_name = self.canonical_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "concept_id": concept_id,
                "canonical_name": canonical_name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        concept_id = UUID(d.pop("concept_id"))

        canonical_name = d.pop("canonical_name")

        seller_taxonomy_breadcrumb_item = cls(
            concept_id=concept_id,
            canonical_name=canonical_name,
        )

        seller_taxonomy_breadcrumb_item.additional_properties = d
        return seller_taxonomy_breadcrumb_item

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
