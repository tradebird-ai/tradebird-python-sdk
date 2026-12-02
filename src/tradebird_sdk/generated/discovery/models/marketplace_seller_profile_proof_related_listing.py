from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.marketplace_category_root_kind import MarketplaceCategoryRootKind

T = TypeVar("T", bound="MarketplaceSellerProfileProofRelatedListing")


@_attrs_define
class MarketplaceSellerProfileProofRelatedListing:
    """
    Attributes:
        kind (MarketplaceCategoryRootKind):
        label (str):
        url (str):
    """

    kind: MarketplaceCategoryRootKind
    label: str
    url: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        label = self.label

        url = self.url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
                "label": label,
                "url": url,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = MarketplaceCategoryRootKind(d.pop("kind"))

        label = d.pop("label")

        url = d.pop("url")

        marketplace_seller_profile_proof_related_listing = cls(
            kind=kind,
            label=label,
            url=url,
        )

        marketplace_seller_profile_proof_related_listing.additional_properties = d
        return marketplace_seller_profile_proof_related_listing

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
