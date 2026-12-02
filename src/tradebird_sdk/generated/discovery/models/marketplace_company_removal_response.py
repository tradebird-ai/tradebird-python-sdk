from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.marketplace_company_removal import MarketplaceCompanyRemoval


T = TypeVar("T", bound="MarketplaceCompanyRemovalResponse")


@_attrs_define
class MarketplaceCompanyRemovalResponse:
    """
    Attributes:
        removal (MarketplaceCompanyRemoval):
    """

    removal: MarketplaceCompanyRemoval
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        removal = self.removal.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "removal": removal,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.marketplace_company_removal import MarketplaceCompanyRemoval  # noqa: PLC0415

        d = dict(src_dict)
        removal = MarketplaceCompanyRemoval.from_dict(d.pop("removal"))

        marketplace_company_removal_response = cls(
            removal=removal,
        )

        marketplace_company_removal_response.additional_properties = d
        return marketplace_company_removal_response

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
