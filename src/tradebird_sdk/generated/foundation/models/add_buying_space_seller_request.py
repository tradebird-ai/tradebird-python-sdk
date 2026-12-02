from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AddBuyingSpaceSellerRequest")


@_attrs_define
class AddBuyingSpaceSellerRequest:
    """
    Attributes:
        seller_name (str):
        seller_website (str | Unset):
        seller_email (str | Unset):
        seller_notes (str | Unset):
        recipient_email (str | Unset):
        recipient_name (str | Unset):
        notes (str | Unset):
    """

    seller_name: str
    seller_website: str | Unset = UNSET
    seller_email: str | Unset = UNSET
    seller_notes: str | Unset = UNSET
    recipient_email: str | Unset = UNSET
    recipient_name: str | Unset = UNSET
    notes: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        seller_name = self.seller_name

        seller_website = self.seller_website

        seller_email = self.seller_email

        seller_notes = self.seller_notes

        recipient_email = self.recipient_email

        recipient_name = self.recipient_name

        notes = self.notes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "seller_name": seller_name,
            }
        )
        if seller_website is not UNSET:
            field_dict["seller_website"] = seller_website
        if seller_email is not UNSET:
            field_dict["seller_email"] = seller_email
        if seller_notes is not UNSET:
            field_dict["seller_notes"] = seller_notes
        if recipient_email is not UNSET:
            field_dict["recipient_email"] = recipient_email
        if recipient_name is not UNSET:
            field_dict["recipient_name"] = recipient_name
        if notes is not UNSET:
            field_dict["notes"] = notes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        seller_name = d.pop("seller_name")

        seller_website = d.pop("seller_website", UNSET)

        seller_email = d.pop("seller_email", UNSET)

        seller_notes = d.pop("seller_notes", UNSET)

        recipient_email = d.pop("recipient_email", UNSET)

        recipient_name = d.pop("recipient_name", UNSET)

        notes = d.pop("notes", UNSET)

        add_buying_space_seller_request = cls(
            seller_name=seller_name,
            seller_website=seller_website,
            seller_email=seller_email,
            seller_notes=seller_notes,
            recipient_email=recipient_email,
            recipient_name=recipient_name,
            notes=notes,
        )

        add_buying_space_seller_request.additional_properties = d
        return add_buying_space_seller_request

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
