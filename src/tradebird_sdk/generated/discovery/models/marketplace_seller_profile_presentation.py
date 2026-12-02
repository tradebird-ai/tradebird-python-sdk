from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.marketplace_seller_profile_presentation_kind import (
    MarketplaceSellerProfilePresentationKind,
)
from ..models.marketplace_seller_profile_seller_contact import MarketplaceSellerProfileSellerContact

T = TypeVar("T", bound="MarketplaceSellerProfilePresentation")


@_attrs_define
class MarketplaceSellerProfilePresentation:
    """
    Attributes:
        kind (MarketplaceSellerProfilePresentationKind):
        seller_contact (MarketplaceSellerProfileSellerContact):
    """

    kind: MarketplaceSellerProfilePresentationKind
    seller_contact: MarketplaceSellerProfileSellerContact
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        seller_contact = self.seller_contact.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
                "sellerContact": seller_contact,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = MarketplaceSellerProfilePresentationKind(d.pop("kind"))

        seller_contact = MarketplaceSellerProfileSellerContact(d.pop("sellerContact"))

        marketplace_seller_profile_presentation = cls(
            kind=kind,
            seller_contact=seller_contact,
        )

        marketplace_seller_profile_presentation.additional_properties = d
        return marketplace_seller_profile_presentation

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
