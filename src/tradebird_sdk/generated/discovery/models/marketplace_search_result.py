from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.marketplace_search_result_type import MarketplaceSearchResultType

if TYPE_CHECKING:
    from ..models.marketplace_seller_interaction import MarketplaceSellerInteraction
    from ..models.marketplace_visual import MarketplaceVisual


T = TypeVar("T", bound="MarketplaceSearchResult")


@_attrs_define
class MarketplaceSearchResult:
    """
    Attributes:
        id (UUID):
        type_ (MarketplaceSearchResultType):
        title (str):
        slug (str):
        url (str):
        summary (None | str):
        visual (MarketplaceVisual | None):
        seller_interaction (MarketplaceSellerInteraction | None):
        matched_terms (list[str]):
        display_terms (list[str]):
        original_terms (list[str]):
        locations (list[str]):
    """

    id: UUID
    type_: MarketplaceSearchResultType
    title: str
    slug: str
    url: str
    summary: None | str
    visual: MarketplaceVisual | None
    seller_interaction: MarketplaceSellerInteraction | None
    matched_terms: list[str]
    display_terms: list[str]
    original_terms: list[str]
    locations: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.marketplace_seller_interaction import (
            MarketplaceSellerInteraction,  # noqa: PLC0415
        )
        from ..models.marketplace_visual import MarketplaceVisual  # noqa: PLC0415

        id = str(self.id)

        type_ = self.type_.value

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

        seller_interaction: dict[str, Any] | None
        if isinstance(self.seller_interaction, MarketplaceSellerInteraction):
            seller_interaction = self.seller_interaction.to_dict()
        else:
            seller_interaction = self.seller_interaction

        matched_terms = self.matched_terms

        display_terms = self.display_terms

        original_terms = self.original_terms

        locations = self.locations

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "type": type_,
                "title": title,
                "slug": slug,
                "url": url,
                "summary": summary,
                "visual": visual,
                "sellerInteraction": seller_interaction,
                "matchedTerms": matched_terms,
                "displayTerms": display_terms,
                "originalTerms": original_terms,
                "locations": locations,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.marketplace_seller_interaction import (
            MarketplaceSellerInteraction,  # noqa: PLC0415
        )
        from ..models.marketplace_visual import MarketplaceVisual  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        type_ = MarketplaceSearchResultType(d.pop("type"))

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

        def _parse_seller_interaction(data: object) -> MarketplaceSellerInteraction | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                seller_interaction_type_0 = MarketplaceSellerInteraction.from_dict(data)

                return seller_interaction_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MarketplaceSellerInteraction | None, data)

        seller_interaction = _parse_seller_interaction(d.pop("sellerInteraction"))

        matched_terms = cast(list[str], d.pop("matchedTerms"))

        display_terms = cast(list[str], d.pop("displayTerms"))

        original_terms = cast(list[str], d.pop("originalTerms"))

        locations = cast(list[str], d.pop("locations"))

        marketplace_search_result = cls(
            id=id,
            type_=type_,
            title=title,
            slug=slug,
            url=url,
            summary=summary,
            visual=visual,
            seller_interaction=seller_interaction,
            matched_terms=matched_terms,
            display_terms=display_terms,
            original_terms=original_terms,
            locations=locations,
        )

        marketplace_search_result.additional_properties = d
        return marketplace_search_result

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
