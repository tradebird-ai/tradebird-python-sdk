from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.supported_locale import SupportedLocale
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.marketplace_seller_profile_action import MarketplaceSellerProfileAction
    from ..models.marketplace_seller_profile_area import MarketplaceSellerProfileArea
    from ..models.marketplace_seller_profile_capability_concept import (
        MarketplaceSellerProfileCapabilityConcept,
    )
    from ..models.marketplace_seller_profile_category_link import (
        MarketplaceSellerProfileCategoryLink,
    )
    from ..models.marketplace_seller_profile_detail_group import MarketplaceSellerProfileDetailGroup
    from ..models.marketplace_seller_profile_highlight import MarketplaceSellerProfileHighlight
    from ..models.marketplace_seller_profile_identity import MarketplaceSellerProfileIdentity
    from ..models.marketplace_seller_profile_listing import MarketplaceSellerProfileListing
    from ..models.marketplace_seller_profile_media import MarketplaceSellerProfileMedia
    from ..models.marketplace_seller_profile_presentation import (
        MarketplaceSellerProfilePresentation,
    )
    from ..models.marketplace_seller_profile_proof import MarketplaceSellerProfileProof


T = TypeVar("T", bound="MarketplaceSellerProfilePage")


@_attrs_define
class MarketplaceSellerProfilePage:
    """
    Attributes:
        canonical_url (str):
        updated_at (datetime.datetime):
        seller (MarketplaceSellerProfileIdentity):
        presentation (MarketplaceSellerProfilePresentation):
        media (MarketplaceSellerProfileMedia):
        profile_areas (list[MarketplaceSellerProfileArea]):
        products (list[MarketplaceSellerProfileListing]):
        services (list[MarketplaceSellerProfileListing]):
        proof (list[MarketplaceSellerProfileProof]):
        detail_groups (list[MarketplaceSellerProfileDetailGroup]):
        category_links (list[MarketplaceSellerProfileCategoryLink]):
        primary_category (MarketplaceSellerProfileCategoryLink | None):
        highlights (list[MarketplaceSellerProfileHighlight]):
        capability_concepts (list[MarketplaceSellerProfileCapabilityConcept]):
        primary_action (MarketplaceSellerProfileAction):
        secondary_actions (list[MarketplaceSellerProfileAction]):
        administrative_actions (list[MarketplaceSellerProfileAction]):
        content_locale (SupportedLocale | Unset):
        available_locales (list[SupportedLocale] | Unset):
    """

    canonical_url: str
    updated_at: datetime.datetime
    seller: MarketplaceSellerProfileIdentity
    presentation: MarketplaceSellerProfilePresentation
    media: MarketplaceSellerProfileMedia
    profile_areas: list[MarketplaceSellerProfileArea]
    products: list[MarketplaceSellerProfileListing]
    services: list[MarketplaceSellerProfileListing]
    proof: list[MarketplaceSellerProfileProof]
    detail_groups: list[MarketplaceSellerProfileDetailGroup]
    category_links: list[MarketplaceSellerProfileCategoryLink]
    primary_category: MarketplaceSellerProfileCategoryLink | None
    highlights: list[MarketplaceSellerProfileHighlight]
    capability_concepts: list[MarketplaceSellerProfileCapabilityConcept]
    primary_action: MarketplaceSellerProfileAction
    secondary_actions: list[MarketplaceSellerProfileAction]
    administrative_actions: list[MarketplaceSellerProfileAction]
    content_locale: SupportedLocale | Unset = UNSET
    available_locales: list[SupportedLocale] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.marketplace_seller_profile_category_link import (
            MarketplaceSellerProfileCategoryLink,  # noqa: PLC0415
        )

        canonical_url = self.canonical_url

        updated_at = self.updated_at.isoformat()

        seller = self.seller.to_dict()

        presentation = self.presentation.to_dict()

        media = self.media.to_dict()

        profile_areas = []
        for profile_areas_item_data in self.profile_areas:
            profile_areas_item = profile_areas_item_data.to_dict()
            profile_areas.append(profile_areas_item)

        products = []
        for products_item_data in self.products:
            products_item = products_item_data.to_dict()
            products.append(products_item)

        services = []
        for services_item_data in self.services:
            services_item = services_item_data.to_dict()
            services.append(services_item)

        proof = []
        for proof_item_data in self.proof:
            proof_item = proof_item_data.to_dict()
            proof.append(proof_item)

        detail_groups = []
        for detail_groups_item_data in self.detail_groups:
            detail_groups_item = detail_groups_item_data.to_dict()
            detail_groups.append(detail_groups_item)

        category_links = []
        for category_links_item_data in self.category_links:
            category_links_item = category_links_item_data.to_dict()
            category_links.append(category_links_item)

        primary_category: dict[str, Any] | None
        if isinstance(self.primary_category, MarketplaceSellerProfileCategoryLink):
            primary_category = self.primary_category.to_dict()
        else:
            primary_category = self.primary_category

        highlights = []
        for highlights_item_data in self.highlights:
            highlights_item = highlights_item_data.to_dict()
            highlights.append(highlights_item)

        capability_concepts = []
        for capability_concepts_item_data in self.capability_concepts:
            capability_concepts_item = capability_concepts_item_data.to_dict()
            capability_concepts.append(capability_concepts_item)

        primary_action = self.primary_action.to_dict()

        secondary_actions = []
        for secondary_actions_item_data in self.secondary_actions:
            secondary_actions_item = secondary_actions_item_data.to_dict()
            secondary_actions.append(secondary_actions_item)

        administrative_actions = []
        for administrative_actions_item_data in self.administrative_actions:
            administrative_actions_item = administrative_actions_item_data.to_dict()
            administrative_actions.append(administrative_actions_item)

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
                "canonicalUrl": canonical_url,
                "updatedAt": updated_at,
                "seller": seller,
                "presentation": presentation,
                "media": media,
                "profileAreas": profile_areas,
                "products": products,
                "services": services,
                "proof": proof,
                "detailGroups": detail_groups,
                "categoryLinks": category_links,
                "primaryCategory": primary_category,
                "highlights": highlights,
                "capabilityConcepts": capability_concepts,
                "primaryAction": primary_action,
                "secondaryActions": secondary_actions,
                "administrativeActions": administrative_actions,
            }
        )
        if content_locale is not UNSET:
            field_dict["contentLocale"] = content_locale
        if available_locales is not UNSET:
            field_dict["availableLocales"] = available_locales

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.marketplace_seller_profile_action import (
            MarketplaceSellerProfileAction,  # noqa: PLC0415
        )
        from ..models.marketplace_seller_profile_area import (
            MarketplaceSellerProfileArea,  # noqa: PLC0415
        )
        from ..models.marketplace_seller_profile_capability_concept import (
            MarketplaceSellerProfileCapabilityConcept,  # noqa: PLC0415
        )
        from ..models.marketplace_seller_profile_category_link import (
            MarketplaceSellerProfileCategoryLink,  # noqa: PLC0415
        )
        from ..models.marketplace_seller_profile_detail_group import (
            MarketplaceSellerProfileDetailGroup,  # noqa: PLC0415
        )
        from ..models.marketplace_seller_profile_highlight import (
            MarketplaceSellerProfileHighlight,  # noqa: PLC0415
        )
        from ..models.marketplace_seller_profile_identity import (
            MarketplaceSellerProfileIdentity,  # noqa: PLC0415
        )
        from ..models.marketplace_seller_profile_listing import (
            MarketplaceSellerProfileListing,  # noqa: PLC0415
        )
        from ..models.marketplace_seller_profile_media import (
            MarketplaceSellerProfileMedia,  # noqa: PLC0415
        )
        from ..models.marketplace_seller_profile_presentation import (
            MarketplaceSellerProfilePresentation,  # noqa: PLC0415
        )
        from ..models.marketplace_seller_profile_proof import (
            MarketplaceSellerProfileProof,  # noqa: PLC0415
        )

        d = dict(src_dict)
        canonical_url = d.pop("canonicalUrl")

        updated_at = datetime.datetime.fromisoformat(d.pop("updatedAt"))

        seller = MarketplaceSellerProfileIdentity.from_dict(d.pop("seller"))

        presentation = MarketplaceSellerProfilePresentation.from_dict(d.pop("presentation"))

        media = MarketplaceSellerProfileMedia.from_dict(d.pop("media"))

        profile_areas = []
        _profile_areas = d.pop("profileAreas")
        for profile_areas_item_data in _profile_areas:
            profile_areas_item = MarketplaceSellerProfileArea.from_dict(profile_areas_item_data)

            profile_areas.append(profile_areas_item)

        products = []
        _products = d.pop("products")
        for products_item_data in _products:
            products_item = MarketplaceSellerProfileListing.from_dict(products_item_data)

            products.append(products_item)

        services = []
        _services = d.pop("services")
        for services_item_data in _services:
            services_item = MarketplaceSellerProfileListing.from_dict(services_item_data)

            services.append(services_item)

        proof = []
        _proof = d.pop("proof")
        for proof_item_data in _proof:
            proof_item = MarketplaceSellerProfileProof.from_dict(proof_item_data)

            proof.append(proof_item)

        detail_groups = []
        _detail_groups = d.pop("detailGroups")
        for detail_groups_item_data in _detail_groups:
            detail_groups_item = MarketplaceSellerProfileDetailGroup.from_dict(
                detail_groups_item_data
            )

            detail_groups.append(detail_groups_item)

        category_links = []
        _category_links = d.pop("categoryLinks")
        for category_links_item_data in _category_links:
            category_links_item = MarketplaceSellerProfileCategoryLink.from_dict(
                category_links_item_data
            )

            category_links.append(category_links_item)

        def _parse_primary_category(data: object) -> MarketplaceSellerProfileCategoryLink | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                primary_category_type_0 = MarketplaceSellerProfileCategoryLink.from_dict(data)

                return primary_category_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MarketplaceSellerProfileCategoryLink | None, data)

        primary_category = _parse_primary_category(d.pop("primaryCategory"))

        highlights = []
        _highlights = d.pop("highlights")
        for highlights_item_data in _highlights:
            highlights_item = MarketplaceSellerProfileHighlight.from_dict(highlights_item_data)

            highlights.append(highlights_item)

        capability_concepts = []
        _capability_concepts = d.pop("capabilityConcepts")
        for capability_concepts_item_data in _capability_concepts:
            capability_concepts_item = MarketplaceSellerProfileCapabilityConcept.from_dict(
                capability_concepts_item_data
            )

            capability_concepts.append(capability_concepts_item)

        primary_action = MarketplaceSellerProfileAction.from_dict(d.pop("primaryAction"))

        secondary_actions = []
        _secondary_actions = d.pop("secondaryActions")
        for secondary_actions_item_data in _secondary_actions:
            secondary_actions_item = MarketplaceSellerProfileAction.from_dict(
                secondary_actions_item_data
            )

            secondary_actions.append(secondary_actions_item)

        administrative_actions = []
        _administrative_actions = d.pop("administrativeActions")
        for administrative_actions_item_data in _administrative_actions:
            administrative_actions_item = MarketplaceSellerProfileAction.from_dict(
                administrative_actions_item_data
            )

            administrative_actions.append(administrative_actions_item)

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

        marketplace_seller_profile_page = cls(
            canonical_url=canonical_url,
            updated_at=updated_at,
            seller=seller,
            presentation=presentation,
            media=media,
            profile_areas=profile_areas,
            products=products,
            services=services,
            proof=proof,
            detail_groups=detail_groups,
            category_links=category_links,
            primary_category=primary_category,
            highlights=highlights,
            capability_concepts=capability_concepts,
            primary_action=primary_action,
            secondary_actions=secondary_actions,
            administrative_actions=administrative_actions,
            content_locale=content_locale,
            available_locales=available_locales,
        )

        marketplace_seller_profile_page.additional_properties = d
        return marketplace_seller_profile_page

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
