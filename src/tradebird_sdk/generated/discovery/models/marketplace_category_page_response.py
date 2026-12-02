from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.marketplace_category_page import MarketplaceCategoryPage


T = TypeVar("T", bound="MarketplaceCategoryPageResponse")


@_attrs_define
class MarketplaceCategoryPageResponse:
    """
    Attributes:
        category (MarketplaceCategoryPage):
    """

    category: MarketplaceCategoryPage
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        category = self.category.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "category": category,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.marketplace_category_page import MarketplaceCategoryPage  # noqa: PLC0415

        d = dict(src_dict)
        category = MarketplaceCategoryPage.from_dict(d.pop("category"))

        marketplace_category_page_response = cls(
            category=category,
        )

        marketplace_category_page_response.additional_properties = d
        return marketplace_category_page_response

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
