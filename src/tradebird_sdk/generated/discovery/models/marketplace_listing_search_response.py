from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.marketplace_listing_search_mode import MarketplaceListingSearchMode
from ..models.supported_locale import SupportedLocale
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.marketplace_category_link import MarketplaceCategoryLink
    from ..models.marketplace_listing_search_applied_facet import (
        MarketplaceListingSearchAppliedFacet,
    )
    from ..models.marketplace_listing_search_filter_group import MarketplaceListingSearchFilterGroup
    from ..models.marketplace_listing_search_pagination import MarketplaceListingSearchPagination
    from ..models.marketplace_listing_search_resolved_category import (
        MarketplaceListingSearchResolvedCategory,
    )
    from ..models.marketplace_listing_search_result import MarketplaceListingSearchResult
    from ..models.marketplace_listing_search_seller_match import MarketplaceListingSearchSellerMatch


T = TypeVar("T", bound="MarketplaceListingSearchResponse")


@_attrs_define
class MarketplaceListingSearchResponse:
    """
    Attributes:
        query (str):
        mode (MarketplaceListingSearchMode):
        resolved_category (MarketplaceListingSearchResolvedCategory | None):
        category_directions (list[MarketplaceCategoryLink]):
        seller_match (MarketplaceListingSearchSellerMatch | None):
        results (list[MarketplaceListingSearchResult]):
        filter_groups (list[MarketplaceListingSearchFilterGroup]):
        applied_facets (list[MarketplaceListingSearchAppliedFacet]):
        pagination (MarketplaceListingSearchPagination):
        content_locale (SupportedLocale | Unset):
        available_locales (list[SupportedLocale] | Unset):
    """

    query: str
    mode: MarketplaceListingSearchMode
    resolved_category: MarketplaceListingSearchResolvedCategory | None
    category_directions: list[MarketplaceCategoryLink]
    seller_match: MarketplaceListingSearchSellerMatch | None
    results: list[MarketplaceListingSearchResult]
    filter_groups: list[MarketplaceListingSearchFilterGroup]
    applied_facets: list[MarketplaceListingSearchAppliedFacet]
    pagination: MarketplaceListingSearchPagination
    content_locale: SupportedLocale | Unset = UNSET
    available_locales: list[SupportedLocale] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.marketplace_listing_search_resolved_category import (
            MarketplaceListingSearchResolvedCategory,  # noqa: PLC0415
        )
        from ..models.marketplace_listing_search_seller_match import (
            MarketplaceListingSearchSellerMatch,  # noqa: PLC0415
        )

        query = self.query

        mode = self.mode.value

        resolved_category: dict[str, Any] | None
        if isinstance(self.resolved_category, MarketplaceListingSearchResolvedCategory):
            resolved_category = self.resolved_category.to_dict()
        else:
            resolved_category = self.resolved_category

        category_directions = []
        for category_directions_item_data in self.category_directions:
            category_directions_item = category_directions_item_data.to_dict()
            category_directions.append(category_directions_item)

        seller_match: dict[str, Any] | None
        if isinstance(self.seller_match, MarketplaceListingSearchSellerMatch):
            seller_match = self.seller_match.to_dict()
        else:
            seller_match = self.seller_match

        results = []
        for results_item_data in self.results:
            results_item = results_item_data.to_dict()
            results.append(results_item)

        filter_groups = []
        for filter_groups_item_data in self.filter_groups:
            filter_groups_item = filter_groups_item_data.to_dict()
            filter_groups.append(filter_groups_item)

        applied_facets = []
        for applied_facets_item_data in self.applied_facets:
            applied_facets_item = applied_facets_item_data.to_dict()
            applied_facets.append(applied_facets_item)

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
                "mode": mode,
                "resolvedCategory": resolved_category,
                "categoryDirections": category_directions,
                "sellerMatch": seller_match,
                "results": results,
                "filterGroups": filter_groups,
                "appliedFacets": applied_facets,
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
        from ..models.marketplace_category_link import MarketplaceCategoryLink  # noqa: PLC0415
        from ..models.marketplace_listing_search_applied_facet import (
            MarketplaceListingSearchAppliedFacet,  # noqa: PLC0415
        )
        from ..models.marketplace_listing_search_filter_group import (
            MarketplaceListingSearchFilterGroup,  # noqa: PLC0415
        )
        from ..models.marketplace_listing_search_pagination import (
            MarketplaceListingSearchPagination,  # noqa: PLC0415
        )
        from ..models.marketplace_listing_search_resolved_category import (
            MarketplaceListingSearchResolvedCategory,  # noqa: PLC0415
        )
        from ..models.marketplace_listing_search_result import (
            MarketplaceListingSearchResult,  # noqa: PLC0415
        )
        from ..models.marketplace_listing_search_seller_match import (
            MarketplaceListingSearchSellerMatch,  # noqa: PLC0415
        )

        d = dict(src_dict)
        query = d.pop("query")

        mode = MarketplaceListingSearchMode(d.pop("mode"))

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

        category_directions = []
        _category_directions = d.pop("categoryDirections")
        for category_directions_item_data in _category_directions:
            category_directions_item = MarketplaceCategoryLink.from_dict(
                category_directions_item_data
            )

            category_directions.append(category_directions_item)

        def _parse_seller_match(data: object) -> MarketplaceListingSearchSellerMatch | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                seller_match_type_0 = MarketplaceListingSearchSellerMatch.from_dict(data)

                return seller_match_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MarketplaceListingSearchSellerMatch | None, data)

        seller_match = _parse_seller_match(d.pop("sellerMatch"))

        results = []
        _results = d.pop("results")
        for results_item_data in _results:
            results_item = MarketplaceListingSearchResult.from_dict(results_item_data)

            results.append(results_item)

        filter_groups = []
        _filter_groups = d.pop("filterGroups")
        for filter_groups_item_data in _filter_groups:
            filter_groups_item = MarketplaceListingSearchFilterGroup.from_dict(
                filter_groups_item_data
            )

            filter_groups.append(filter_groups_item)

        applied_facets = []
        _applied_facets = d.pop("appliedFacets")
        for applied_facets_item_data in _applied_facets:
            applied_facets_item = MarketplaceListingSearchAppliedFacet.from_dict(
                applied_facets_item_data
            )

            applied_facets.append(applied_facets_item)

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

        marketplace_listing_search_response = cls(
            query=query,
            mode=mode,
            resolved_category=resolved_category,
            category_directions=category_directions,
            seller_match=seller_match,
            results=results,
            filter_groups=filter_groups,
            applied_facets=applied_facets,
            pagination=pagination,
            content_locale=content_locale,
            available_locales=available_locales,
        )

        marketplace_listing_search_response.additional_properties = d
        return marketplace_listing_search_response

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
