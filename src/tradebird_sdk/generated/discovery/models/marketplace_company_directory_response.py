from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.supported_locale import SupportedLocale
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.marketplace_company_directory_category_filter import (
        MarketplaceCompanyDirectoryCategoryFilter,
    )
    from ..models.marketplace_company_directory_country_filter import (
        MarketplaceCompanyDirectoryCountryFilter,
    )
    from ..models.marketplace_company_directory_item import MarketplaceCompanyDirectoryItem
    from ..models.marketplace_listing_search_pagination import MarketplaceListingSearchPagination
    from ..models.marketplace_listing_search_resolved_category import (
        MarketplaceListingSearchResolvedCategory,
    )


T = TypeVar("T", bound="MarketplaceCompanyDirectoryResponse")


@_attrs_define
class MarketplaceCompanyDirectoryResponse:
    """
    Attributes:
        query (str):
        resolved_category (MarketplaceListingSearchResolvedCategory | None):
        results (list[MarketplaceCompanyDirectoryItem]):
        category_filters (list[MarketplaceCompanyDirectoryCategoryFilter]):
        country_filters (list[MarketplaceCompanyDirectoryCountryFilter]):
        pagination (MarketplaceListingSearchPagination):
        content_locale (SupportedLocale | Unset):
        available_locales (list[SupportedLocale] | Unset):
    """

    query: str
    resolved_category: MarketplaceListingSearchResolvedCategory | None
    results: list[MarketplaceCompanyDirectoryItem]
    category_filters: list[MarketplaceCompanyDirectoryCategoryFilter]
    country_filters: list[MarketplaceCompanyDirectoryCountryFilter]
    pagination: MarketplaceListingSearchPagination
    content_locale: SupportedLocale | Unset = UNSET
    available_locales: list[SupportedLocale] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.marketplace_listing_search_resolved_category import (
            MarketplaceListingSearchResolvedCategory,  # noqa: PLC0415
        )

        query = self.query

        resolved_category: dict[str, Any] | None
        if isinstance(self.resolved_category, MarketplaceListingSearchResolvedCategory):
            resolved_category = self.resolved_category.to_dict()
        else:
            resolved_category = self.resolved_category

        results = []
        for results_item_data in self.results:
            results_item = results_item_data.to_dict()
            results.append(results_item)

        category_filters = []
        for category_filters_item_data in self.category_filters:
            category_filters_item = category_filters_item_data.to_dict()
            category_filters.append(category_filters_item)

        country_filters = []
        for country_filters_item_data in self.country_filters:
            country_filters_item = country_filters_item_data.to_dict()
            country_filters.append(country_filters_item)

        pagination = self.pagination.to_dict()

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
                "query": query,
                "resolvedCategory": resolved_category,
                "results": results,
                "categoryFilters": category_filters,
                "countryFilters": country_filters,
                "pagination": pagination,
            }
        )
        if content_locale is not UNSET:
            field_dict["contentLocale"] = content_locale
        if available_locales is not UNSET:
            field_dict["availableLocales"] = available_locales

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.marketplace_company_directory_category_filter import (
            MarketplaceCompanyDirectoryCategoryFilter,  # noqa: PLC0415
        )
        from ..models.marketplace_company_directory_country_filter import (
            MarketplaceCompanyDirectoryCountryFilter,  # noqa: PLC0415
        )
        from ..models.marketplace_company_directory_item import (
            MarketplaceCompanyDirectoryItem,  # noqa: PLC0415
        )
        from ..models.marketplace_listing_search_pagination import (
            MarketplaceListingSearchPagination,  # noqa: PLC0415
        )
        from ..models.marketplace_listing_search_resolved_category import (
            MarketplaceListingSearchResolvedCategory,  # noqa: PLC0415
        )

        d = dict(src_dict)
        query = d.pop("query")

        def _parse_resolved_category(
            data: object,
        ) -> MarketplaceListingSearchResolvedCategory | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                resolved_category_type_0 = MarketplaceListingSearchResolvedCategory.from_dict(data)

                return resolved_category_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MarketplaceListingSearchResolvedCategory | None, data)

        resolved_category = _parse_resolved_category(d.pop("resolvedCategory"))

        results = []
        _results = d.pop("results")
        for results_item_data in _results:
            results_item = MarketplaceCompanyDirectoryItem.from_dict(results_item_data)

            results.append(results_item)

        category_filters = []
        _category_filters = d.pop("categoryFilters")
        for category_filters_item_data in _category_filters:
            category_filters_item = MarketplaceCompanyDirectoryCategoryFilter.from_dict(
                category_filters_item_data
            )

            category_filters.append(category_filters_item)

        country_filters = []
        _country_filters = d.pop("countryFilters")
        for country_filters_item_data in _country_filters:
            country_filters_item = MarketplaceCompanyDirectoryCountryFilter.from_dict(
                country_filters_item_data
            )

            country_filters.append(country_filters_item)

        pagination = MarketplaceListingSearchPagination.from_dict(d.pop("pagination"))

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

        marketplace_company_directory_response = cls(
            query=query,
            resolved_category=resolved_category,
            results=results,
            category_filters=category_filters,
            country_filters=country_filters,
            pagination=pagination,
            content_locale=content_locale,
            available_locales=available_locales,
        )

        marketplace_company_directory_response.additional_properties = d
        return marketplace_company_directory_response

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
