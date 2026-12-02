from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="MarketplaceCategoryPageCounts")


@_attrs_define
class MarketplaceCategoryPageCounts:
    """
    Attributes:
        companies (int):
        related_categories (int):
    """

    companies: int
    related_categories: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        companies = self.companies

        related_categories = self.related_categories

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "companies": companies,
                "relatedCategories": related_categories,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        companies = d.pop("companies")

        related_categories = d.pop("relatedCategories")

        marketplace_category_page_counts = cls(
            companies=companies,
            related_categories=related_categories,
        )

        marketplace_category_page_counts.additional_properties = d
        return marketplace_category_page_counts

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
