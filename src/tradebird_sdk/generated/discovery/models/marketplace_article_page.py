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
    from ..models.marketplace_article_media import MarketplaceArticleMedia
    from ..models.marketplace_article_next_action import MarketplaceArticleNextAction
    from ..models.marketplace_article_relationship import MarketplaceArticleRelationship


T = TypeVar("T", bound="MarketplaceArticlePage")


@_attrs_define
class MarketplaceArticlePage:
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
        lead_media (MarketplaceArticleMedia | None):
        body_markdown (str):
        social_preview_media (MarketplaceArticleMedia | None):
        inline_media (list[MarketplaceArticleMedia]):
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
    lead_media: MarketplaceArticleMedia | None
    body_markdown: str
    social_preview_media: MarketplaceArticleMedia | None
    inline_media: list[MarketplaceArticleMedia]
    related_entities: list[MarketplaceArticleRelationship]
    next_actions: list[MarketplaceArticleNextAction]
    content_locale: SupportedLocale | Unset = UNSET
    available_locales: list[SupportedLocale] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.marketplace_article_media import MarketplaceArticleMedia  # noqa: PLC0415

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

        lead_media: dict[str, Any] | None
        if isinstance(self.lead_media, MarketplaceArticleMedia):
            lead_media = self.lead_media.to_dict()
        else:
            lead_media = self.lead_media

        body_markdown = self.body_markdown

        social_preview_media: dict[str, Any] | None
        if isinstance(self.social_preview_media, MarketplaceArticleMedia):
            social_preview_media = self.social_preview_media.to_dict()
        else:
            social_preview_media = self.social_preview_media

        inline_media = []
        for inline_media_item_data in self.inline_media:
            inline_media_item = inline_media_item_data.to_dict()
            inline_media.append(inline_media_item)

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
                "leadMedia": lead_media,
                "bodyMarkdown": body_markdown,
                "socialPreviewMedia": social_preview_media,
                "inlineMedia": inline_media,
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
        from ..models.marketplace_article_media import MarketplaceArticleMedia  # noqa: PLC0415
        from ..models.marketplace_article_next_action import (
            MarketplaceArticleNextAction,  # noqa: PLC0415
        )
        from ..models.marketplace_article_relationship import (
            MarketplaceArticleRelationship,  # noqa: PLC0415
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

        def _parse_lead_media(data: object) -> MarketplaceArticleMedia | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                lead_media_type_0 = MarketplaceArticleMedia.from_dict(data)

                return lead_media_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MarketplaceArticleMedia | None, data)

        lead_media = _parse_lead_media(d.pop("leadMedia"))

        body_markdown = d.pop("bodyMarkdown")

        def _parse_social_preview_media(data: object) -> MarketplaceArticleMedia | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                social_preview_media_type_0 = MarketplaceArticleMedia.from_dict(data)

                return social_preview_media_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MarketplaceArticleMedia | None, data)

        social_preview_media = _parse_social_preview_media(d.pop("socialPreviewMedia"))

        inline_media = []
        _inline_media = d.pop("inlineMedia")
        for inline_media_item_data in _inline_media:
            inline_media_item = MarketplaceArticleMedia.from_dict(inline_media_item_data)

            inline_media.append(inline_media_item)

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

        marketplace_article_page = cls(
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
            lead_media=lead_media,
            body_markdown=body_markdown,
            social_preview_media=social_preview_media,
            inline_media=inline_media,
            related_entities=related_entities,
            next_actions=next_actions,
            content_locale=content_locale,
            available_locales=available_locales,
        )

        marketplace_article_page.additional_properties = d
        return marketplace_article_page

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
