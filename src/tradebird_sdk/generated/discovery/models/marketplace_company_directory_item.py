from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.marketplace_company_directory_highlight import (
        MarketplaceCompanyDirectoryHighlight,
    )
    from ..models.marketplace_seller_profile_location import MarketplaceSellerProfileLocation
    from ..models.marketplace_visual import MarketplaceVisual


T = TypeVar("T", bound="MarketplaceCompanyDirectoryItem")


@_attrs_define
class MarketplaceCompanyDirectoryItem:
    """
    Attributes:
        id (UUID):
        name (str):
        slug (str):
        url (str):
        positioning (None | str):
        visual (MarketplaceVisual | None):
        primary_location (MarketplaceSellerProfileLocation | None):
        product_count (int):
        service_count (int):
        highlights (list[MarketplaceCompanyDirectoryHighlight]):
    """

    id: UUID
    name: str
    slug: str
    url: str
    positioning: None | str
    visual: MarketplaceVisual | None
    primary_location: MarketplaceSellerProfileLocation | None
    product_count: int
    service_count: int
    highlights: list[MarketplaceCompanyDirectoryHighlight]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.marketplace_seller_profile_location import (
            MarketplaceSellerProfileLocation,  # noqa: PLC0415
        )
        from ..models.marketplace_visual import MarketplaceVisual  # noqa: PLC0415

        id = str(self.id)

        name = self.name

        slug = self.slug

        url = self.url

        positioning: None | str
        positioning = self.positioning

        visual: dict[str, Any] | None
        if isinstance(self.visual, MarketplaceVisual):
            visual = self.visual.to_dict()
        else:
            visual = self.visual

        primary_location: dict[str, Any] | None
        if isinstance(self.primary_location, MarketplaceSellerProfileLocation):
            primary_location = self.primary_location.to_dict()
        else:
            primary_location = self.primary_location

        product_count = self.product_count

        service_count = self.service_count

        highlights = []
        for highlights_item_data in self.highlights:
            highlights_item = highlights_item_data.to_dict()
            highlights.append(highlights_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "slug": slug,
                "url": url,
                "positioning": positioning,
                "visual": visual,
                "primaryLocation": primary_location,
                "productCount": product_count,
                "serviceCount": service_count,
                "highlights": highlights,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.marketplace_company_directory_highlight import (
            MarketplaceCompanyDirectoryHighlight,  # noqa: PLC0415
        )
        from ..models.marketplace_seller_profile_location import (
            MarketplaceSellerProfileLocation,  # noqa: PLC0415
        )
        from ..models.marketplace_visual import MarketplaceVisual  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        slug = d.pop("slug")

        url = d.pop("url")

        def _parse_positioning(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        positioning = _parse_positioning(d.pop("positioning"))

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

        def _parse_primary_location(data: object) -> MarketplaceSellerProfileLocation | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                primary_location_type_0 = MarketplaceSellerProfileLocation.from_dict(data)

                return primary_location_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MarketplaceSellerProfileLocation | None, data)

        primary_location = _parse_primary_location(d.pop("primaryLocation"))

        product_count = d.pop("productCount")

        service_count = d.pop("serviceCount")

        highlights = []
        _highlights = d.pop("highlights")
        for highlights_item_data in _highlights:
            highlights_item = MarketplaceCompanyDirectoryHighlight.from_dict(highlights_item_data)

            highlights.append(highlights_item)

        marketplace_company_directory_item = cls(
            id=id,
            name=name,
            slug=slug,
            url=url,
            positioning=positioning,
            visual=visual,
            primary_location=primary_location,
            product_count=product_count,
            service_count=service_count,
            highlights=highlights,
        )

        marketplace_company_directory_item.additional_properties = d
        return marketplace_company_directory_item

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
