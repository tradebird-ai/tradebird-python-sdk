from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.supported_locale import SupportedLocale
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.marketplace_category_breadcrumb import MarketplaceCategoryBreadcrumb
    from ..models.marketplace_category_child_group import MarketplaceCategoryChildGroup
    from ..models.marketplace_category_link import MarketplaceCategoryLink
    from ..models.marketplace_public_listing_card import MarketplacePublicListingCard


T = TypeVar("T", bound="MarketplacePublicCategory")


@_attrs_define
class MarketplacePublicCategory:
    """
    Attributes:
        category (MarketplaceCategoryLink):
        summary (None | str):
        nearest_broad_concept_id (UUID):
        breadcrumbs (list[MarketplaceCategoryBreadcrumb]):
        broad_siblings (list[MarketplaceCategoryLink]):
        children (list[MarketplaceCategoryLink]):
        child_groups (list[MarketplaceCategoryChildGroup]):
        representative_listings (list[MarketplacePublicListingCard]):
        listing_total (int):
        updated_at (datetime.datetime):
        content_locale (SupportedLocale | Unset):
        available_locales (list[SupportedLocale] | Unset):
    """

    category: MarketplaceCategoryLink
    summary: None | str
    nearest_broad_concept_id: UUID
    breadcrumbs: list[MarketplaceCategoryBreadcrumb]
    broad_siblings: list[MarketplaceCategoryLink]
    children: list[MarketplaceCategoryLink]
    child_groups: list[MarketplaceCategoryChildGroup]
    representative_listings: list[MarketplacePublicListingCard]
    listing_total: int
    updated_at: datetime.datetime
    content_locale: SupportedLocale | Unset = UNSET
    available_locales: list[SupportedLocale] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        category = self.category.to_dict()

        summary: None | str
        summary = self.summary

        nearest_broad_concept_id = str(self.nearest_broad_concept_id)

        breadcrumbs = []
        for breadcrumbs_item_data in self.breadcrumbs:
            breadcrumbs_item = breadcrumbs_item_data.to_dict()
            breadcrumbs.append(breadcrumbs_item)

        broad_siblings = []
        for broad_siblings_item_data in self.broad_siblings:
            broad_siblings_item = broad_siblings_item_data.to_dict()
            broad_siblings.append(broad_siblings_item)

        children = []
        for children_item_data in self.children:
            children_item = children_item_data.to_dict()
            children.append(children_item)

        child_groups = []
        for child_groups_item_data in self.child_groups:
            child_groups_item = child_groups_item_data.to_dict()
            child_groups.append(child_groups_item)

        representative_listings = []
        for representative_listings_item_data in self.representative_listings:
            representative_listings_item = representative_listings_item_data.to_dict()
            representative_listings.append(representative_listings_item)

        listing_total = self.listing_total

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
                "category": category,
                "summary": summary,
                "nearestBroadConceptId": nearest_broad_concept_id,
                "breadcrumbs": breadcrumbs,
                "broadSiblings": broad_siblings,
                "children": children,
                "childGroups": child_groups,
                "representativeListings": representative_listings,
                "listingTotal": listing_total,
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
        from ..models.marketplace_category_breadcrumb import (
            MarketplaceCategoryBreadcrumb,  # noqa: PLC0415
        )
        from ..models.marketplace_category_child_group import (
            MarketplaceCategoryChildGroup,  # noqa: PLC0415
        )
        from ..models.marketplace_category_link import MarketplaceCategoryLink  # noqa: PLC0415
        from ..models.marketplace_public_listing_card import (
            MarketplacePublicListingCard,  # noqa: PLC0415
        )

        d = dict(src_dict)
        category = MarketplaceCategoryLink.from_dict(d.pop("category"))

        def _parse_summary(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        summary = _parse_summary(d.pop("summary"))

        nearest_broad_concept_id = UUID(d.pop("nearestBroadConceptId"))

        breadcrumbs = []
        _breadcrumbs = d.pop("breadcrumbs")
        for breadcrumbs_item_data in _breadcrumbs:
            breadcrumbs_item = MarketplaceCategoryBreadcrumb.from_dict(breadcrumbs_item_data)

            breadcrumbs.append(breadcrumbs_item)

        broad_siblings = []
        _broad_siblings = d.pop("broadSiblings")
        for broad_siblings_item_data in _broad_siblings:
            broad_siblings_item = MarketplaceCategoryLink.from_dict(broad_siblings_item_data)

            broad_siblings.append(broad_siblings_item)

        children = []
        _children = d.pop("children")
        for children_item_data in _children:
            children_item = MarketplaceCategoryLink.from_dict(children_item_data)

            children.append(children_item)

        child_groups = []
        _child_groups = d.pop("childGroups")
        for child_groups_item_data in _child_groups:
            child_groups_item = MarketplaceCategoryChildGroup.from_dict(child_groups_item_data)

            child_groups.append(child_groups_item)

        representative_listings = []
        _representative_listings = d.pop("representativeListings")
        for representative_listings_item_data in _representative_listings:
            representative_listings_item = MarketplacePublicListingCard.from_dict(
                representative_listings_item_data
            )

            representative_listings.append(representative_listings_item)

        listing_total = d.pop("listingTotal")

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

        marketplace_public_category = cls(
            category=category,
            summary=summary,
            nearest_broad_concept_id=nearest_broad_concept_id,
            breadcrumbs=breadcrumbs,
            broad_siblings=broad_siblings,
            children=children,
            child_groups=child_groups,
            representative_listings=representative_listings,
            listing_total=listing_total,
            updated_at=updated_at,
            content_locale=content_locale,
            available_locales=available_locales,
        )

        marketplace_public_category.additional_properties = d
        return marketplace_public_category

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
