from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.marketplace_seller_interaction_kind import MarketplaceSellerInteractionKind
from ..models.marketplace_seller_interaction_status import MarketplaceSellerInteractionStatus

T = TypeVar("T", bound="MarketplaceSellerInteraction")


@_attrs_define
class MarketplaceSellerInteraction:
    """
    Attributes:
        kind (MarketplaceSellerInteractionKind):
        status (MarketplaceSellerInteractionStatus):
        label (str):
    """

    kind: MarketplaceSellerInteractionKind
    status: MarketplaceSellerInteractionStatus
    label: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        status = self.status.value

        label = self.label

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
                "status": status,
                "label": label,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = MarketplaceSellerInteractionKind(d.pop("kind"))

        status = MarketplaceSellerInteractionStatus(d.pop("status"))

        label = d.pop("label")

        marketplace_seller_interaction = cls(
            kind=kind,
            status=status,
            label=label,
        )

        marketplace_seller_interaction.additional_properties = d
        return marketplace_seller_interaction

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
