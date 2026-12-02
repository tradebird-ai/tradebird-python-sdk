from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.marketplace_seller_interaction import MarketplaceSellerInteraction
    from ..models.marketplace_seller_profile_website import MarketplaceSellerProfileWebsite
    from ..models.marketplace_visual import MarketplaceVisual


T = TypeVar("T", bound="MarketplacePublishedCompanySummary")


@_attrs_define
class MarketplacePublishedCompanySummary:
    """
    Attributes:
        id (UUID):
        name (str):
        slug (str):
        url (str):
        visual (MarketplaceVisual | None):
        seller_interaction (MarketplaceSellerInteraction | None):
        website (MarketplaceSellerProfileWebsite | None):
        locations (list[str]):
        summary (None | str):
    """

    id: UUID
    name: str
    slug: str
    url: str
    visual: MarketplaceVisual | None
    seller_interaction: MarketplaceSellerInteraction | None
    website: MarketplaceSellerProfileWebsite | None
    locations: list[str]
    summary: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.marketplace_seller_interaction import (
            MarketplaceSellerInteraction,  # noqa: PLC0415
        )
        from ..models.marketplace_seller_profile_website import (
            MarketplaceSellerProfileWebsite,  # noqa: PLC0415
        )
        from ..models.marketplace_visual import MarketplaceVisual  # noqa: PLC0415

        id = str(self.id)

        name = self.name

        slug = self.slug

        url = self.url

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

        website: dict[str, Any] | None
        if isinstance(self.website, MarketplaceSellerProfileWebsite):
            website = self.website.to_dict()
        else:
            website = self.website

        locations = self.locations

        summary: None | str
        summary = self.summary

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "slug": slug,
                "url": url,
                "visual": visual,
                "sellerInteraction": seller_interaction,
                "website": website,
                "locations": locations,
                "summary": summary,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.marketplace_seller_interaction import (
            MarketplaceSellerInteraction,  # noqa: PLC0415
        )
        from ..models.marketplace_seller_profile_website import (
            MarketplaceSellerProfileWebsite,  # noqa: PLC0415
        )
        from ..models.marketplace_visual import MarketplaceVisual  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        slug = d.pop("slug")

        url = d.pop("url")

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

        def _parse_website(data: object) -> MarketplaceSellerProfileWebsite | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                website_type_0 = MarketplaceSellerProfileWebsite.from_dict(data)

                return website_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MarketplaceSellerProfileWebsite | None, data)

        website = _parse_website(d.pop("website"))

        locations = cast(list[str], d.pop("locations"))

        def _parse_summary(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        summary = _parse_summary(d.pop("summary"))

        marketplace_published_company_summary = cls(
            id=id,
            name=name,
            slug=slug,
            url=url,
            visual=visual,
            seller_interaction=seller_interaction,
            website=website,
            locations=locations,
            summary=summary,
        )

        marketplace_published_company_summary.additional_properties = d
        return marketplace_published_company_summary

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
