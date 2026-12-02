from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="MarketplaceListingSearchAppliedFacet")


@_attrs_define
class MarketplaceListingSearchAppliedFacet:
    """
    Attributes:
        facet_code (str):
        facet_label (str):
        option_code (str):
        option_label (str):
    """

    facet_code: str
    facet_label: str
    option_code: str
    option_label: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        facet_code = self.facet_code

        facet_label = self.facet_label

        option_code = self.option_code

        option_label = self.option_label

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "facetCode": facet_code,
                "facetLabel": facet_label,
                "optionCode": option_code,
                "optionLabel": option_label,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        facet_code = d.pop("facetCode")

        facet_label = d.pop("facetLabel")

        option_code = d.pop("optionCode")

        option_label = d.pop("optionLabel")

        marketplace_listing_search_applied_facet = cls(
            facet_code=facet_code,
            facet_label=facet_label,
            option_code=option_code,
            option_label=option_label,
        )

        marketplace_listing_search_applied_facet.additional_properties = d
        return marketplace_listing_search_applied_facet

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
