from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.marketplace_seller_profile_action_kind import MarketplaceSellerProfileActionKind

T = TypeVar("T", bound="MarketplaceSellerProfileAction")


@_attrs_define
class MarketplaceSellerProfileAction:
    """
    Attributes:
        kind (MarketplaceSellerProfileActionKind):
        label (str):
        href (None | str):
        requires_authentication (bool):
    """

    kind: MarketplaceSellerProfileActionKind
    label: str
    href: None | str
    requires_authentication: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        label = self.label

        href: None | str
        href = self.href

        requires_authentication = self.requires_authentication

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
                "label": label,
                "href": href,
                "requiresAuthentication": requires_authentication,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = MarketplaceSellerProfileActionKind(d.pop("kind"))

        label = d.pop("label")

        def _parse_href(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        href = _parse_href(d.pop("href"))

        requires_authentication = d.pop("requiresAuthentication")

        marketplace_seller_profile_action = cls(
            kind=kind,
            label=label,
            href=href,
            requires_authentication=requires_authentication,
        )

        marketplace_seller_profile_action.additional_properties = d
        return marketplace_seller_profile_action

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
