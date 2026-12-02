from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.supported_locale import SupportedLocale
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.marketplace_category_page_counts import MarketplaceCategoryPageCounts
    from ..models.marketplace_search_result import MarketplaceSearchResult
    from ..models.marketplace_visual import MarketplaceVisual


T = TypeVar("T", bound="MarketplaceCategoryPage")


@_attrs_define
class MarketplaceCategoryPage:
    """
    Attributes:
        id (UUID):
        concept_type (str):
        title (str):
        slug (str):
        url (str):
        summary (None | str):
        visual (MarketplaceVisual | None):
        display_terms (list[str]):
        original_terms (list[str]):
        related_terms (list[str]):
        companies (list[MarketplaceSearchResult]):
        related_categories (list[MarketplaceSearchResult]):
        counts (MarketplaceCategoryPageCounts):
        content_locale (SupportedLocale | Unset):
        available_locales (list[SupportedLocale] | Unset):
    """

    id: UUID
    concept_type: str
    title: str
    slug: str
    url: str
    summary: None | str
    visual: MarketplaceVisual | None
    display_terms: list[str]
    original_terms: list[str]
    related_terms: list[str]
    companies: list[MarketplaceSearchResult]
    related_categories: list[MarketplaceSearchResult]
    counts: MarketplaceCategoryPageCounts
    content_locale: SupportedLocale | Unset = UNSET
    available_locales: list[SupportedLocale] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.marketplace_visual import MarketplaceVisual  # noqa: PLC0415

        id = str(self.id)

        concept_type = self.concept_type

        title = self.title

        slug = self.slug

        url = self.url

        summary: None | str
        summary = self.summary

        visual: dict[str, Any] | None
        if isinstance(self.visual, MarketplaceVisual):
            visual = self.visual.to_dict()
        else:
            visual = self.visual

        display_terms = self.display_terms

        original_terms = self.original_terms

        related_terms = self.related_terms

        companies = []
        for companies_item_data in self.companies:
            companies_item = companies_item_data.to_dict()
            companies.append(companies_item)

        related_categories = []
        for related_categories_item_data in self.related_categories:
            related_categories_item = related_categories_item_data.to_dict()
            related_categories.append(related_categories_item)

        counts = self.counts.to_dict()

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
                "id": id,
                "conceptType": concept_type,
                "title": title,
                "slug": slug,
                "url": url,
                "summary": summary,
                "visual": visual,
                "displayTerms": display_terms,
                "originalTerms": original_terms,
                "relatedTerms": related_terms,
                "companies": companies,
                "relatedCategories": related_categories,
                "counts": counts,
            }
        )
        if content_locale is not UNSET:
            field_dict["contentLocale"] = content_locale
        if available_locales is not UNSET:
            field_dict["availableLocales"] = available_locales

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.marketplace_category_page_counts import (
            MarketplaceCategoryPageCounts,  # noqa: PLC0415
        )
        from ..models.marketplace_search_result import MarketplaceSearchResult  # noqa: PLC0415
        from ..models.marketplace_visual import MarketplaceVisual  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        concept_type = d.pop("conceptType")

        title = d.pop("title")

        slug = d.pop("slug")

        url = d.pop("url")

        def _parse_summary(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        summary = _parse_summary(d.pop("summary"))

        def _parse_visual(data: object) -> MarketplaceVisual | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                visual_type_0 = MarketplaceVisual.from_dict(data)

                return visual_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MarketplaceVisual | None, data)

        visual = _parse_visual(d.pop("visual"))

        display_terms = cast(list[str], d.pop("displayTerms"))

        original_terms = cast(list[str], d.pop("originalTerms"))

        related_terms = cast(list[str], d.pop("relatedTerms"))

        companies = []
        _companies = d.pop("companies")
        for companies_item_data in _companies:
            companies_item = MarketplaceSearchResult.from_dict(companies_item_data)

            companies.append(companies_item)

        related_categories = []
        _related_categories = d.pop("relatedCategories")
        for related_categories_item_data in _related_categories:
            related_categories_item = MarketplaceSearchResult.from_dict(
                related_categories_item_data
            )

            related_categories.append(related_categories_item)

        counts = MarketplaceCategoryPageCounts.from_dict(d.pop("counts"))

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

        marketplace_category_page = cls(
            id=id,
            concept_type=concept_type,
            title=title,
            slug=slug,
            url=url,
            summary=summary,
            visual=visual,
            display_terms=display_terms,
            original_terms=original_terms,
            related_terms=related_terms,
            companies=companies,
            related_categories=related_categories,
            counts=counts,
            content_locale=content_locale,
            available_locales=available_locales,
        )

        marketplace_category_page.additional_properties = d
        return marketplace_category_page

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
