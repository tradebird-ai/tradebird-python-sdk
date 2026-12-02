from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.marketplace_category_breadcrumb import MarketplaceCategoryBreadcrumb
    from ..models.marketplace_category_link import MarketplaceCategoryLink


T = TypeVar("T", bound="MarketplaceCompanyDirectoryCategoryFilter")


@_attrs_define
class MarketplaceCompanyDirectoryCategoryFilter:
    """
    Attributes:
        category (MarketplaceCategoryLink):
        breadcrumbs (list[MarketplaceCategoryBreadcrumb]):
        count (int):
        selected (bool):
    """

    category: MarketplaceCategoryLink
    breadcrumbs: list[MarketplaceCategoryBreadcrumb]
    count: int
    selected: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        category = self.category.to_dict()

        breadcrumbs = []
        for breadcrumbs_item_data in self.breadcrumbs:
            breadcrumbs_item = breadcrumbs_item_data.to_dict()
            breadcrumbs.append(breadcrumbs_item)

        count = self.count

        selected = self.selected

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "category": category,
                "breadcrumbs": breadcrumbs,
                "count": count,
                "selected": selected,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.marketplace_category_breadcrumb import (
            MarketplaceCategoryBreadcrumb,  # noqa: PLC0415
        )
        from ..models.marketplace_category_link import MarketplaceCategoryLink  # noqa: PLC0415

        d = dict(src_dict)
        category = MarketplaceCategoryLink.from_dict(d.pop("category"))

        breadcrumbs = []
        _breadcrumbs = d.pop("breadcrumbs")
        for breadcrumbs_item_data in _breadcrumbs:
            breadcrumbs_item = MarketplaceCategoryBreadcrumb.from_dict(breadcrumbs_item_data)

            breadcrumbs.append(breadcrumbs_item)

        count = d.pop("count")

        selected = d.pop("selected")

        marketplace_company_directory_category_filter = cls(
            category=category,
            breadcrumbs=breadcrumbs,
            count=count,
            selected=selected,
        )

        marketplace_company_directory_category_filter.additional_properties = d
        return marketplace_company_directory_category_filter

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
