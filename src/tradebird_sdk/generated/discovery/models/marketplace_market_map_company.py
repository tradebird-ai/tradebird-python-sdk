from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.marketplace_market_map_location_precision import MarketplaceMarketMapLocationPrecision
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.marketplace_market_map_company_source import MarketplaceMarketMapCompanySource
    from ..models.marketplace_market_map_highlight import MarketplaceMarketMapHighlight
    from ..models.marketplace_seller_profile_media_item import MarketplaceSellerProfileMediaItem


T = TypeVar("T", bound="MarketplaceMarketMapCompany")


@_attrs_define
class MarketplaceMarketMapCompany:
    """
    Attributes:
        map_company_id (UUID):
        company_id (UUID):
        company_slug (str):
        name (str):
        logo (MarketplaceSellerProfileMediaItem | None):
        summary (str):
        canonical_url (str):
        positioning (str):
        inclusion_reason (str):
        location_label (None | str):
        country_code (None | str):
        latitude (float | None):
        longitude (float | None):
        location_precision (MarketplaceMarketMapLocationPrecision | None):
        segment_slugs (list[str]):
        product_highlights (list[str]):
        service_highlights (list[str]):
        sources (list[MarketplaceMarketMapCompanySource]):
        address (None | str | Unset): Published address matching the map marker, when unambiguous.
        product_details (list[MarketplaceMarketMapHighlight] | Unset): Localized highlights with published product links
            where an exact match exists.
        service_details (list[MarketplaceMarketMapHighlight] | Unset): Localized highlights with published service links
            where an exact match exists.
    """

    map_company_id: UUID
    company_id: UUID
    company_slug: str
    name: str
    logo: MarketplaceSellerProfileMediaItem | None
    summary: str
    canonical_url: str
    positioning: str
    inclusion_reason: str
    location_label: None | str
    country_code: None | str
    latitude: float | None
    longitude: float | None
    location_precision: MarketplaceMarketMapLocationPrecision | None
    segment_slugs: list[str]
    product_highlights: list[str]
    service_highlights: list[str]
    sources: list[MarketplaceMarketMapCompanySource]
    address: None | str | Unset = UNSET
    product_details: list[MarketplaceMarketMapHighlight] | Unset = UNSET
    service_details: list[MarketplaceMarketMapHighlight] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.marketplace_seller_profile_media_item import (
            MarketplaceSellerProfileMediaItem,  # noqa: PLC0415
        )

        map_company_id = str(self.map_company_id)

        company_id = str(self.company_id)

        company_slug = self.company_slug

        name = self.name

        logo: dict[str, Any] | None
        if isinstance(self.logo, MarketplaceSellerProfileMediaItem):
            logo = self.logo.to_dict()
        else:
            logo = self.logo

        summary = self.summary

        canonical_url = self.canonical_url

        positioning = self.positioning

        inclusion_reason = self.inclusion_reason

        location_label: None | str
        location_label = self.location_label

        country_code: None | str
        country_code = self.country_code

        latitude: float | None
        latitude = self.latitude

        longitude: float | None
        longitude = self.longitude

        location_precision: None | str
        if isinstance(self.location_precision, MarketplaceMarketMapLocationPrecision):
            location_precision = self.location_precision.value
        else:
            location_precision = self.location_precision

        segment_slugs = self.segment_slugs

        product_highlights = self.product_highlights

        service_highlights = self.service_highlights

        sources = []
        for sources_item_data in self.sources:
            sources_item = sources_item_data.to_dict()
            sources.append(sources_item)

        address: None | str | Unset
        if isinstance(self.address, Unset):
            address = UNSET
        else:
            address = self.address

        product_details: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.product_details, Unset):
            product_details = []
            for product_details_item_data in self.product_details:
                product_details_item = product_details_item_data.to_dict()
                product_details.append(product_details_item)

        service_details: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.service_details, Unset):
            service_details = []
            for service_details_item_data in self.service_details:
                service_details_item = service_details_item_data.to_dict()
                service_details.append(service_details_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "mapCompanyId": map_company_id,
                "companyId": company_id,
                "companySlug": company_slug,
                "name": name,
                "logo": logo,
                "summary": summary,
                "canonicalUrl": canonical_url,
                "positioning": positioning,
                "inclusionReason": inclusion_reason,
                "locationLabel": location_label,
                "countryCode": country_code,
                "latitude": latitude,
                "longitude": longitude,
                "locationPrecision": location_precision,
                "segmentSlugs": segment_slugs,
                "productHighlights": product_highlights,
                "serviceHighlights": service_highlights,
                "sources": sources,
            }
        )
        if address is not UNSET:
            field_dict["address"] = address
        if product_details is not UNSET:
            field_dict["productDetails"] = product_details
        if service_details is not UNSET:
            field_dict["serviceDetails"] = service_details

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.marketplace_market_map_company_source import (
            MarketplaceMarketMapCompanySource,  # noqa: PLC0415
        )
        from ..models.marketplace_market_map_highlight import (
            MarketplaceMarketMapHighlight,  # noqa: PLC0415
        )
        from ..models.marketplace_seller_profile_media_item import (
            MarketplaceSellerProfileMediaItem,  # noqa: PLC0415
        )

        d = dict(src_dict)
        map_company_id = UUID(d.pop("mapCompanyId"))

        company_id = UUID(d.pop("companyId"))

        company_slug = d.pop("companySlug")

        name = d.pop("name")

        def _parse_logo(data: object) -> MarketplaceSellerProfileMediaItem | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                logo_type_0 = MarketplaceSellerProfileMediaItem.from_dict(data)

                return logo_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MarketplaceSellerProfileMediaItem | None, data)

        logo = _parse_logo(d.pop("logo"))

        summary = d.pop("summary")

        canonical_url = d.pop("canonicalUrl")

        positioning = d.pop("positioning")

        inclusion_reason = d.pop("inclusionReason")

        def _parse_location_label(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        location_label = _parse_location_label(d.pop("locationLabel"))

        def _parse_country_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        country_code = _parse_country_code(d.pop("countryCode"))

        def _parse_latitude(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        latitude = _parse_latitude(d.pop("latitude"))

        def _parse_longitude(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        longitude = _parse_longitude(d.pop("longitude"))

        def _parse_location_precision(data: object) -> MarketplaceMarketMapLocationPrecision | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                location_precision_type_0 = MarketplaceMarketMapLocationPrecision(data)

                return location_precision_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MarketplaceMarketMapLocationPrecision | None, data)

        location_precision = _parse_location_precision(d.pop("locationPrecision"))

        segment_slugs = cast(list[str], d.pop("segmentSlugs"))

        product_highlights = cast(list[str], d.pop("productHighlights"))

        service_highlights = cast(list[str], d.pop("serviceHighlights"))

        sources = []
        _sources = d.pop("sources")
        for sources_item_data in _sources:
            sources_item = MarketplaceMarketMapCompanySource.from_dict(sources_item_data)

            sources.append(sources_item)

        def _parse_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        address = _parse_address(d.pop("address", UNSET))

        _product_details = d.pop("productDetails", UNSET)
        product_details: list[MarketplaceMarketMapHighlight] | Unset = UNSET
        if _product_details is not UNSET:
            product_details = []
            for product_details_item_data in _product_details:
                product_details_item = MarketplaceMarketMapHighlight.from_dict(
                    product_details_item_data
                )

                product_details.append(product_details_item)

        _service_details = d.pop("serviceDetails", UNSET)
        service_details: list[MarketplaceMarketMapHighlight] | Unset = UNSET
        if _service_details is not UNSET:
            service_details = []
            for service_details_item_data in _service_details:
                service_details_item = MarketplaceMarketMapHighlight.from_dict(
                    service_details_item_data
                )

                service_details.append(service_details_item)

        marketplace_market_map_company = cls(
            map_company_id=map_company_id,
            company_id=company_id,
            company_slug=company_slug,
            name=name,
            logo=logo,
            summary=summary,
            canonical_url=canonical_url,
            positioning=positioning,
            inclusion_reason=inclusion_reason,
            location_label=location_label,
            country_code=country_code,
            latitude=latitude,
            longitude=longitude,
            location_precision=location_precision,
            segment_slugs=segment_slugs,
            product_highlights=product_highlights,
            service_highlights=service_highlights,
            sources=sources,
            address=address,
            product_details=product_details,
            service_details=service_details,
        )

        marketplace_market_map_company.additional_properties = d
        return marketplace_market_map_company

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
