from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.marketplace_market_map_coverage_kind import MarketplaceMarketMapCoverageKind
from ..models.marketplace_market_map_view import MarketplaceMarketMapView
from ..models.supported_locale import SupportedLocale
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.marketplace_article_next_action import MarketplaceArticleNextAction
    from ..models.marketplace_article_relationship import MarketplaceArticleRelationship
    from ..models.marketplace_map_coordinate import MarketplaceMapCoordinate
    from ..models.marketplace_market_map_company import MarketplaceMarketMapCompany
    from ..models.marketplace_market_map_segment import MarketplaceMarketMapSegment
    from ..models.marketplace_market_map_source import MarketplaceMarketMapSource


T = TypeVar("T", bound="MarketplaceMarketMapPage")


@_attrs_define
class MarketplaceMarketMapPage:
    """
    Attributes:
        id (UUID):
        slug (str):
        locale (str):
        title (str):
        summary (str):
        publisher (str):
        author (None | str):
        published_at (datetime.datetime):
        meaningfully_updated_at (datetime.datetime | None):
        canonical_url (str):
        geographic_boundary (str):
        coverage_kind (MarketplaceMarketMapCoverageKind):
        data_as_of (datetime.date):
        default_view (MarketplaceMarketMapView):
        company_count (int):
        segment_count (int):
        preview_image_url (None | str):
        preview_locations (list[MarketplaceMapCoordinate]):
        overview_markdown (str):
        scope_statement (str):
        methodology_markdown (str):
        supports_geography (bool):
        supports_segments (bool):
        segments (list[MarketplaceMarketMapSegment]):
        companies (list[MarketplaceMarketMapCompany]):
        sources (list[MarketplaceMarketMapSource]):
        related_entities (list[MarketplaceArticleRelationship]):
        next_actions (list[MarketplaceArticleNextAction]):
        content_locale (SupportedLocale | Unset):
        available_locales (list[SupportedLocale] | Unset):
    """

    id: UUID
    slug: str
    locale: str
    title: str
    summary: str
    publisher: str
    author: None | str
    published_at: datetime.datetime
    meaningfully_updated_at: datetime.datetime | None
    canonical_url: str
    geographic_boundary: str
    coverage_kind: MarketplaceMarketMapCoverageKind
    data_as_of: datetime.date
    default_view: MarketplaceMarketMapView
    company_count: int
    segment_count: int
    preview_image_url: None | str
    preview_locations: list[MarketplaceMapCoordinate]
    overview_markdown: str
    scope_statement: str
    methodology_markdown: str
    supports_geography: bool
    supports_segments: bool
    segments: list[MarketplaceMarketMapSegment]
    companies: list[MarketplaceMarketMapCompany]
    sources: list[MarketplaceMarketMapSource]
    related_entities: list[MarketplaceArticleRelationship]
    next_actions: list[MarketplaceArticleNextAction]
    content_locale: SupportedLocale | Unset = UNSET
    available_locales: list[SupportedLocale] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        slug = self.slug

        locale = self.locale

        title = self.title

        summary = self.summary

        publisher = self.publisher

        author: None | str
        author = self.author

        published_at = self.published_at.isoformat()

        meaningfully_updated_at: None | str
        if isinstance(self.meaningfully_updated_at, datetime.datetime):
            meaningfully_updated_at = self.meaningfully_updated_at.isoformat()
        else:
            meaningfully_updated_at = self.meaningfully_updated_at

        canonical_url = self.canonical_url

        geographic_boundary = self.geographic_boundary

        coverage_kind = self.coverage_kind.value

        data_as_of = self.data_as_of.isoformat()

        default_view = self.default_view.value

        company_count = self.company_count

        segment_count = self.segment_count

        preview_image_url: None | str
        preview_image_url = self.preview_image_url

        preview_locations = []
        for preview_locations_item_data in self.preview_locations:
            preview_locations_item = preview_locations_item_data.to_dict()
            preview_locations.append(preview_locations_item)

        overview_markdown = self.overview_markdown

        scope_statement = self.scope_statement

        methodology_markdown = self.methodology_markdown

        supports_geography = self.supports_geography

        supports_segments = self.supports_segments

        segments = []
        for segments_item_data in self.segments:
            segments_item = segments_item_data.to_dict()
            segments.append(segments_item)

        companies = []
        for companies_item_data in self.companies:
            companies_item = companies_item_data.to_dict()
            companies.append(companies_item)

        sources = []
        for sources_item_data in self.sources:
            sources_item = sources_item_data.to_dict()
            sources.append(sources_item)

        related_entities = []
        for related_entities_item_data in self.related_entities:
            related_entities_item = related_entities_item_data.to_dict()
            related_entities.append(related_entities_item)

        next_actions = []
        for next_actions_item_data in self.next_actions:
            next_actions_item = next_actions_item_data.to_dict()
            next_actions.append(next_actions_item)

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
                "slug": slug,
                "locale": locale,
                "title": title,
                "summary": summary,
                "publisher": publisher,
                "author": author,
                "publishedAt": published_at,
                "meaningfullyUpdatedAt": meaningfully_updated_at,
                "canonicalUrl": canonical_url,
                "geographicBoundary": geographic_boundary,
                "coverageKind": coverage_kind,
                "dataAsOf": data_as_of,
                "defaultView": default_view,
                "companyCount": company_count,
                "segmentCount": segment_count,
                "previewImageUrl": preview_image_url,
                "previewLocations": preview_locations,
                "overviewMarkdown": overview_markdown,
                "scopeStatement": scope_statement,
                "methodologyMarkdown": methodology_markdown,
                "supportsGeography": supports_geography,
                "supportsSegments": supports_segments,
                "segments": segments,
                "companies": companies,
                "sources": sources,
                "relatedEntities": related_entities,
                "nextActions": next_actions,
            }
        )
        if content_locale is not UNSET:
            field_dict["contentLocale"] = content_locale
        if available_locales is not UNSET:
            field_dict["availableLocales"] = available_locales

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.marketplace_article_next_action import (
            MarketplaceArticleNextAction,  # noqa: PLC0415
        )
        from ..models.marketplace_article_relationship import (
            MarketplaceArticleRelationship,  # noqa: PLC0415
        )
        from ..models.marketplace_map_coordinate import MarketplaceMapCoordinate  # noqa: PLC0415
        from ..models.marketplace_market_map_company import (
            MarketplaceMarketMapCompany,  # noqa: PLC0415
        )
        from ..models.marketplace_market_map_segment import (
            MarketplaceMarketMapSegment,  # noqa: PLC0415
        )
        from ..models.marketplace_market_map_source import (
            MarketplaceMarketMapSource,  # noqa: PLC0415
        )

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        slug = d.pop("slug")

        locale = d.pop("locale")

        title = d.pop("title")

        summary = d.pop("summary")

        publisher = d.pop("publisher")

        def _parse_author(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        author = _parse_author(d.pop("author"))

        published_at = datetime.datetime.fromisoformat(d.pop("publishedAt"))

        def _parse_meaningfully_updated_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                meaningfully_updated_at_type_0 = datetime.datetime.fromisoformat(data)

                return meaningfully_updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        meaningfully_updated_at = _parse_meaningfully_updated_at(d.pop("meaningfullyUpdatedAt"))

        canonical_url = d.pop("canonicalUrl")

        geographic_boundary = d.pop("geographicBoundary")

        coverage_kind = MarketplaceMarketMapCoverageKind(d.pop("coverageKind"))

        data_as_of = datetime.date.fromisoformat(d.pop("dataAsOf"))

        default_view = MarketplaceMarketMapView(d.pop("defaultView"))

        company_count = d.pop("companyCount")

        segment_count = d.pop("segmentCount")

        def _parse_preview_image_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        preview_image_url = _parse_preview_image_url(d.pop("previewImageUrl"))

        preview_locations = []
        _preview_locations = d.pop("previewLocations")
        for preview_locations_item_data in _preview_locations:
            preview_locations_item = MarketplaceMapCoordinate.from_dict(preview_locations_item_data)

            preview_locations.append(preview_locations_item)

        overview_markdown = d.pop("overviewMarkdown")

        scope_statement = d.pop("scopeStatement")

        methodology_markdown = d.pop("methodologyMarkdown")

        supports_geography = d.pop("supportsGeography")

        supports_segments = d.pop("supportsSegments")

        segments = []
        _segments = d.pop("segments")
        for segments_item_data in _segments:
            segments_item = MarketplaceMarketMapSegment.from_dict(segments_item_data)

            segments.append(segments_item)

        companies = []
        _companies = d.pop("companies")
        for companies_item_data in _companies:
            companies_item = MarketplaceMarketMapCompany.from_dict(companies_item_data)

            companies.append(companies_item)

        sources = []
        _sources = d.pop("sources")
        for sources_item_data in _sources:
            sources_item = MarketplaceMarketMapSource.from_dict(sources_item_data)

            sources.append(sources_item)

        related_entities = []
        _related_entities = d.pop("relatedEntities")
        for related_entities_item_data in _related_entities:
            related_entities_item = MarketplaceArticleRelationship.from_dict(
                related_entities_item_data
            )

            related_entities.append(related_entities_item)

        next_actions = []
        _next_actions = d.pop("nextActions")
        for next_actions_item_data in _next_actions:
            next_actions_item = MarketplaceArticleNextAction.from_dict(next_actions_item_data)

            next_actions.append(next_actions_item)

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

        marketplace_market_map_page = cls(
            id=id,
            slug=slug,
            locale=locale,
            title=title,
            summary=summary,
            publisher=publisher,
            author=author,
            published_at=published_at,
            meaningfully_updated_at=meaningfully_updated_at,
            canonical_url=canonical_url,
            geographic_boundary=geographic_boundary,
            coverage_kind=coverage_kind,
            data_as_of=data_as_of,
            default_view=default_view,
            company_count=company_count,
            segment_count=segment_count,
            preview_image_url=preview_image_url,
            preview_locations=preview_locations,
            overview_markdown=overview_markdown,
            scope_statement=scope_statement,
            methodology_markdown=methodology_markdown,
            supports_geography=supports_geography,
            supports_segments=supports_segments,
            segments=segments,
            companies=companies,
            sources=sources,
            related_entities=related_entities,
            next_actions=next_actions,
            content_locale=content_locale,
            available_locales=available_locales,
        )

        marketplace_market_map_page.additional_properties = d
        return marketplace_market_map_page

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
