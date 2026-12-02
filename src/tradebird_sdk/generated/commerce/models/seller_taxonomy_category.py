from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.seller_taxonomy_breadcrumb_item import SellerTaxonomyBreadcrumbItem


T = TypeVar("T", bound="SellerTaxonomyCategory")


@_attrs_define
class SellerTaxonomyCategory:
    """
    Attributes:
        concept_id (UUID):
        canonical_name (str):
        breadcrumb (list[SellerTaxonomyBreadcrumbItem]):
        depth (int):
        has_children (bool):
        selectable (bool):
    """

    concept_id: UUID
    canonical_name: str
    breadcrumb: list[SellerTaxonomyBreadcrumbItem]
    depth: int
    has_children: bool
    selectable: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        concept_id = str(self.concept_id)

        canonical_name = self.canonical_name

        breadcrumb = []
        for breadcrumb_item_data in self.breadcrumb:
            breadcrumb_item = breadcrumb_item_data.to_dict()
            breadcrumb.append(breadcrumb_item)

        depth = self.depth

        has_children = self.has_children

        selectable = self.selectable

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "concept_id": concept_id,
                "canonical_name": canonical_name,
                "breadcrumb": breadcrumb,
                "depth": depth,
                "has_children": has_children,
                "selectable": selectable,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.seller_taxonomy_breadcrumb_item import (
            SellerTaxonomyBreadcrumbItem,  # noqa: PLC0415
        )

        d = dict(src_dict)
        concept_id = UUID(d.pop("concept_id"))

        canonical_name = d.pop("canonical_name")

        breadcrumb = []
        _breadcrumb = d.pop("breadcrumb")
        for breadcrumb_item_data in _breadcrumb:
            breadcrumb_item = SellerTaxonomyBreadcrumbItem.from_dict(breadcrumb_item_data)

            breadcrumb.append(breadcrumb_item)

        depth = d.pop("depth")

        has_children = d.pop("has_children")

        selectable = d.pop("selectable")

        seller_taxonomy_category = cls(
            concept_id=concept_id,
            canonical_name=canonical_name,
            breadcrumb=breadcrumb,
            depth=depth,
            has_children=has_children,
            selectable=selectable,
        )

        seller_taxonomy_category.additional_properties = d
        return seller_taxonomy_category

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
