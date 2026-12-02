from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.supported_locale import SupportedLocale
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.marketplace_category_link import MarketplaceCategoryLink
    from ..models.marketplace_category_root import MarketplaceCategoryRoot
    from ..models.marketplace_public_category import MarketplacePublicCategory


T = TypeVar("T", bound="MarketplaceCategoryRootResponse")


@_attrs_define
class MarketplaceCategoryRootResponse:
    """
    Attributes:
        root (MarketplaceCategoryRoot):
        categories (list[MarketplaceCategoryLink]):
        initial_category (MarketplacePublicCategory | None):
        updated_at (datetime.datetime):
        content_locale (SupportedLocale | Unset):
        available_locales (list[SupportedLocale] | Unset):
    """

    root: MarketplaceCategoryRoot
    categories: list[MarketplaceCategoryLink]
    initial_category: MarketplacePublicCategory | None
    updated_at: datetime.datetime
    content_locale: SupportedLocale | Unset = UNSET
    available_locales: list[SupportedLocale] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.marketplace_public_category import MarketplacePublicCategory  # noqa: PLC0415

        root = self.root.to_dict()

        categories = []
        for categories_item_data in self.categories:
            categories_item = categories_item_data.to_dict()
            categories.append(categories_item)

        initial_category: dict[str, Any] | None
        if isinstance(self.initial_category, MarketplacePublicCategory):
            initial_category = self.initial_category.to_dict()
        else:
            initial_category = self.initial_category

        updated_at = self.updated_at.isoformat()

        content_locale: str | Unset = UNSET
        if not isinstance(self.content_locale, Unset):
            content_locale = self.content_locale.value

        available_locales: list[str] | Unset = UNSET
        if not isinstance(self.available_locales, Unset):
            available_locales = []
            for available_locales_item_data in self.available_locales:
                available_locales_item = available_locales_item_data.value
                available_locales.append(available_locales_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "root": root,
                "categories": categories,
                "initialCategory": initial_category,
                "updatedAt": updated_at,
            }
        )
        if content_locale is not UNSET:
            field_dict["contentLocale"] = content_locale
        if available_locales is not UNSET:
            field_dict["availableLocales"] = available_locales

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.marketplace_category_link import MarketplaceCategoryLink  # noqa: PLC0415
        from ..models.marketplace_category_root import MarketplaceCategoryRoot  # noqa: PLC0415
        from ..models.marketplace_public_category import MarketplacePublicCategory  # noqa: PLC0415

        d = dict(src_dict)
        root = MarketplaceCategoryRoot.from_dict(d.pop("root"))

        categories = []
        _categories = d.pop("categories")
        for categories_item_data in _categories:
            categories_item = MarketplaceCategoryLink.from_dict(categories_item_data)

            categories.append(categories_item)

        def _parse_initial_category(data: object) -> MarketplacePublicCategory | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                initial_category_type_0 = MarketplacePublicCategory.from_dict(data)

                return initial_category_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MarketplacePublicCategory | None, data)

        initial_category = _parse_initial_category(d.pop("initialCategory"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updatedAt"))

        _content_locale = d.pop("contentLocale", UNSET)
        content_locale: SupportedLocale | Unset
        if isinstance(_content_locale, Unset):
            content_locale = UNSET
        else:
            content_locale = SupportedLocale(_content_locale)

        _available_locales = d.pop("availableLocales", UNSET)
        available_locales: list[SupportedLocale] | Unset = UNSET
        if _available_locales is not UNSET:
            available_locales = []
            for available_locales_item_data in _available_locales:
                available_locales_item = SupportedLocale(available_locales_item_data)

                available_locales.append(available_locales_item)

        marketplace_category_root_response = cls(
            root=root,
            categories=categories,
            initial_category=initial_category,
            updated_at=updated_at,
            content_locale=content_locale,
            available_locales=available_locales,
        )

        marketplace_category_root_response.additional_properties = d
        return marketplace_category_root_response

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
