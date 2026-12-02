from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.marketplace_listing_search_filter_group_kind import (
    MarketplaceListingSearchFilterGroupKind,
)

if TYPE_CHECKING:
    from ..models.marketplace_listing_search_filter_option import (
        MarketplaceListingSearchFilterOption,
    )


T = TypeVar("T", bound="MarketplaceListingSearchFilterGroup")


@_attrs_define
class MarketplaceListingSearchFilterGroup:
    """
    Attributes:
        code (str):
        label (str):
        kind (MarketplaceListingSearchFilterGroupKind):
        options (list[MarketplaceListingSearchFilterOption]):
    """

    code: str
    label: str
    kind: MarketplaceListingSearchFilterGroupKind
    options: list[MarketplaceListingSearchFilterOption]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        label = self.label

        kind = self.kind.value

        options = []
        for options_item_data in self.options:
            options_item = options_item_data.to_dict()
            options.append(options_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "code": code,
                "label": label,
                "kind": kind,
                "options": options,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.marketplace_listing_search_filter_option import (
            MarketplaceListingSearchFilterOption,  # noqa: PLC0415
        )

        d = dict(src_dict)
        code = d.pop("code")

        label = d.pop("label")

        kind = MarketplaceListingSearchFilterGroupKind(d.pop("kind"))

        options = []
        _options = d.pop("options")
        for options_item_data in _options:
            options_item = MarketplaceListingSearchFilterOption.from_dict(options_item_data)

            options.append(options_item)

        marketplace_listing_search_filter_group = cls(
            code=code,
            label=label,
            kind=kind,
            options=options,
        )

        marketplace_listing_search_filter_group.additional_properties = d
        return marketplace_listing_search_filter_group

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
