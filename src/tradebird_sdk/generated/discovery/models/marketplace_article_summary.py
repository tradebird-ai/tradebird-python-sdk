from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.marketplace_article_media import MarketplaceArticleMedia


T = TypeVar("T", bound="MarketplaceArticleSummary")


@_attrs_define
class MarketplaceArticleSummary:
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
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.marketplace_article_media import MarketplaceArticleMedia  # noqa: PLC0415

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

        marketplace_article_summary = cls(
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
        )

        marketplace_article_summary.additional_properties = d
        return marketplace_article_summary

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
