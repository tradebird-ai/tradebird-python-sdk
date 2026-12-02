from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.marketplace_company_size import MarketplaceCompanySize

if TYPE_CHECKING:
    from ..models.marketplace_seller_profile_location import MarketplaceSellerProfileLocation
    from ..models.marketplace_seller_profile_website import MarketplaceSellerProfileWebsite


T = TypeVar("T", bound="MarketplaceSellerProfileIdentity")


@_attrs_define
class MarketplaceSellerProfileIdentity:
    """
    Attributes:
        id (UUID):
        name (str):
        slug (str):
        positioning (str):
        about (None | str):
        primary_location (MarketplaceSellerProfileLocation | None):
        locations (list[MarketplaceSellerProfileLocation]):
        website (MarketplaceSellerProfileWebsite | None):
        founded_year (int | None):
        company_size (MarketplaceCompanySize | None):
        industries (list[str]):
    """

    id: UUID
    name: str
    slug: str
    positioning: str
    about: None | str
    primary_location: MarketplaceSellerProfileLocation | None
    locations: list[MarketplaceSellerProfileLocation]
    website: MarketplaceSellerProfileWebsite | None
    founded_year: int | None
    company_size: MarketplaceCompanySize | None
    industries: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.marketplace_seller_profile_location import (
            MarketplaceSellerProfileLocation,  # noqa: PLC0415
        )
        from ..models.marketplace_seller_profile_website import (
            MarketplaceSellerProfileWebsite,  # noqa: PLC0415
        )

        id = str(self.id)

        name = self.name

        slug = self.slug

        positioning = self.positioning

        about: None | str
        about = self.about

        primary_location: dict[str, Any] | None
        if isinstance(self.primary_location, MarketplaceSellerProfileLocation):
            primary_location = self.primary_location.to_dict()
        else:
            primary_location = self.primary_location

        locations = []
        for locations_item_data in self.locations:
            locations_item = locations_item_data.to_dict()
            locations.append(locations_item)

        website: dict[str, Any] | None
        if isinstance(self.website, MarketplaceSellerProfileWebsite):
            website = self.website.to_dict()
        else:
            website = self.website

        founded_year: int | None
        founded_year = self.founded_year

        company_size: None | str
        if isinstance(self.company_size, MarketplaceCompanySize):
            company_size = self.company_size.value
        else:
            company_size = self.company_size

        industries = self.industries

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "slug": slug,
                "positioning": positioning,
                "about": about,
                "primaryLocation": primary_location,
                "locations": locations,
                "website": website,
                "foundedYear": founded_year,
                "companySize": company_size,
                "industries": industries,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.marketplace_seller_profile_location import (
            MarketplaceSellerProfileLocation,  # noqa: PLC0415
        )
        from ..models.marketplace_seller_profile_website import (
            MarketplaceSellerProfileWebsite,  # noqa: PLC0415
        )

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        slug = d.pop("slug")

        positioning = d.pop("positioning")

        def _parse_about(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        about = _parse_about(d.pop("about"))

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

        locations = []
        _locations = d.pop("locations")
        for locations_item_data in _locations:
            locations_item = MarketplaceSellerProfileLocation.from_dict(locations_item_data)

            locations.append(locations_item)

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

        def _parse_founded_year(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        founded_year = _parse_founded_year(d.pop("foundedYear"))

        def _parse_company_size(data: object) -> MarketplaceCompanySize | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                company_size_type_0 = MarketplaceCompanySize(data)

                return company_size_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MarketplaceCompanySize | None, data)

        company_size = _parse_company_size(d.pop("companySize"))

        industries = cast(list[str], d.pop("industries"))

        marketplace_seller_profile_identity = cls(
            id=id,
            name=name,
            slug=slug,
            positioning=positioning,
            about=about,
            primary_location=primary_location,
            locations=locations,
            website=website,
            founded_year=founded_year,
            company_size=company_size,
            industries=industries,
        )

        marketplace_seller_profile_identity.additional_properties = d
        return marketplace_seller_profile_identity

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
