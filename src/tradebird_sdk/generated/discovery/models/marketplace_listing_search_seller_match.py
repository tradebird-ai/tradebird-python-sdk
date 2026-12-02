from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.marketplace_listing_search_seller_link import MarketplaceListingSearchSellerLink
    from ..models.marketplace_visual import MarketplaceVisual


T = TypeVar("T", bound="MarketplaceListingSearchSellerMatch")


@_attrs_define
class MarketplaceListingSearchSellerMatch:
    """
    Attributes:
        id (UUID):
        name (str):
        slug (str):
        url (str):
        summary (None | str):
        visual (MarketplaceVisual | None):
        location (None | str):
        country_code (str):
        listings (list[MarketplaceListingSearchSellerLink]):
    """

    id: UUID
    name: str
    slug: str
    url: str
    summary: None | str
    visual: MarketplaceVisual | None
    location: None | str
    country_code: str
    listings: list[MarketplaceListingSearchSellerLink]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.marketplace_visual import MarketplaceVisual  # noqa: PLC0415

        id = str(self.id)

        name = self.name

        slug = self.slug

        url = self.url

        summary: None | str
        summary = self.summary

        visual: dict[str, Any] | None
        if isinstance(self.visual, MarketplaceVisual):
            visual = self.visual.to_dict()
        else:
            visual = self.visual

        location: None | str
        location = self.location

        country_code = self.country_code

        listings = []
        for listings_item_data in self.listings:
            listings_item = listings_item_data.to_dict()
            listings.append(listings_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "slug": slug,
                "url": url,
                "summary": summary,
                "visual": visual,
                "location": location,
                "countryCode": country_code,
                "listings": listings,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.marketplace_listing_search_seller_link import (
            MarketplaceListingSearchSellerLink,  # noqa: PLC0415
        )
        from ..models.marketplace_visual import MarketplaceVisual  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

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

        def _parse_location(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        location = _parse_location(d.pop("location"))

        country_code = d.pop("countryCode")

        listings = []
        _listings = d.pop("listings")
        for listings_item_data in _listings:
            listings_item = MarketplaceListingSearchSellerLink.from_dict(listings_item_data)

            listings.append(listings_item)

        marketplace_listing_search_seller_match = cls(
            id=id,
            name=name,
            slug=slug,
            url=url,
            summary=summary,
            visual=visual,
            location=location,
            country_code=country_code,
            listings=listings,
        )

        marketplace_listing_search_seller_match.additional_properties = d
        return marketplace_listing_search_seller_match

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
