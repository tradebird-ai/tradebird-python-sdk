from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.seller_profile_change_counts import SellerProfileChangeCounts


T = TypeVar("T", bound="SellerProfileChangeSummary")


@_attrs_define
class SellerProfileChangeSummary:
    """
    Attributes:
        profile_changed (bool):
        profile_areas (SellerProfileChangeCounts):
        product_groups (SellerProfileChangeCounts):
        products (SellerProfileChangeCounts):
        product_variants (SellerProfileChangeCounts):
        services (SellerProfileChangeCounts):
        proof (SellerProfileChangeCounts):
        media (SellerProfileChangeCounts):
        taxonomy_assignments (SellerProfileChangeCounts):
        attributes (SellerProfileChangeCounts):
        total_changes (int):
    """

    profile_changed: bool
    profile_areas: SellerProfileChangeCounts
    product_groups: SellerProfileChangeCounts
    products: SellerProfileChangeCounts
    product_variants: SellerProfileChangeCounts
    services: SellerProfileChangeCounts
    proof: SellerProfileChangeCounts
    media: SellerProfileChangeCounts
    taxonomy_assignments: SellerProfileChangeCounts
    attributes: SellerProfileChangeCounts
    total_changes: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        profile_changed = self.profile_changed

        profile_areas = self.profile_areas.to_dict()

        product_groups = self.product_groups.to_dict()

        products = self.products.to_dict()

        product_variants = self.product_variants.to_dict()

        services = self.services.to_dict()

        proof = self.proof.to_dict()

        media = self.media.to_dict()

        taxonomy_assignments = self.taxonomy_assignments.to_dict()

        attributes = self.attributes.to_dict()

        total_changes = self.total_changes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "profile_changed": profile_changed,
                "profile_areas": profile_areas,
                "product_groups": product_groups,
                "products": products,
                "product_variants": product_variants,
                "services": services,
                "proof": proof,
                "media": media,
                "taxonomy_assignments": taxonomy_assignments,
                "attributes": attributes,
                "total_changes": total_changes,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.seller_profile_change_counts import SellerProfileChangeCounts  # noqa: PLC0415

        d = dict(src_dict)
        profile_changed = d.pop("profile_changed")

        profile_areas = SellerProfileChangeCounts.from_dict(d.pop("profile_areas"))

        product_groups = SellerProfileChangeCounts.from_dict(d.pop("product_groups"))

        products = SellerProfileChangeCounts.from_dict(d.pop("products"))

        product_variants = SellerProfileChangeCounts.from_dict(d.pop("product_variants"))

        services = SellerProfileChangeCounts.from_dict(d.pop("services"))

        proof = SellerProfileChangeCounts.from_dict(d.pop("proof"))

        media = SellerProfileChangeCounts.from_dict(d.pop("media"))

        taxonomy_assignments = SellerProfileChangeCounts.from_dict(d.pop("taxonomy_assignments"))

        attributes = SellerProfileChangeCounts.from_dict(d.pop("attributes"))

        total_changes = d.pop("total_changes")

        seller_profile_change_summary = cls(
            profile_changed=profile_changed,
            profile_areas=profile_areas,
            product_groups=product_groups,
            products=products,
            product_variants=product_variants,
            services=services,
            proof=proof,
            media=media,
            taxonomy_assignments=taxonomy_assignments,
            attributes=attributes,
            total_changes=total_changes,
        )

        seller_profile_change_summary.additional_properties = d
        return seller_profile_change_summary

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
