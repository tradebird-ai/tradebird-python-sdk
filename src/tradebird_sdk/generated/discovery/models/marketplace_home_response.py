from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.supported_locale import SupportedLocale
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.marketplace_home_category_group import MarketplaceHomeCategoryGroup
    from ..models.marketplace_public_listing_card import MarketplacePublicListingCard


T = TypeVar("T", bound="MarketplaceHomeResponse")


@_attrs_define
class MarketplaceHomeResponse:
    """
    Attributes:
        product_category_groups (list[MarketplaceHomeCategoryGroup]):
        service_category_groups (list[MarketplaceHomeCategoryGroup]):
        products (list[MarketplacePublicListingCard]):
        services (list[MarketplacePublicListingCard]):
        updated_at (datetime.datetime):
        content_locale (SupportedLocale | Unset):
        available_locales (list[SupportedLocale] | Unset):
    """

    product_category_groups: list[MarketplaceHomeCategoryGroup]
    service_category_groups: list[MarketplaceHomeCategoryGroup]
    products: list[MarketplacePublicListingCard]
    services: list[MarketplacePublicListingCard]
    updated_at: datetime.datetime
    content_locale: SupportedLocale | Unset = UNSET
    available_locales: list[SupportedLocale] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        product_category_groups = []
        for product_category_groups_item_data in self.product_category_groups:
            product_category_groups_item = product_category_groups_item_data.to_dict()
            product_category_groups.append(product_category_groups_item)

        service_category_groups = []
        for service_category_groups_item_data in self.service_category_groups:
            service_category_groups_item = service_category_groups_item_data.to_dict()
            service_category_groups.append(service_category_groups_item)

        products = []
        for products_item_data in self.products:
            products_item = products_item_data.to_dict()
            products.append(products_item)

        services = []
        for services_item_data in self.services:
            services_item = services_item_data.to_dict()
            services.append(services_item)

        updated_at = self.updated_at.isoformat()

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
                "productCategoryGroups": product_category_groups,
                "serviceCategoryGroups": service_category_groups,
                "products": products,
                "services": services,
                "updatedAt": updated_at,
            }
        )
        if content_locale is not UNSET:
            field_dict["contentLocale"] = content_locale
        if available_locales is not UNSET:
            field_dict["availableLocales"] = available_locales

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.marketplace_home_category_group import (
            MarketplaceHomeCategoryGroup,  # noqa: PLC0415
        )
        from ..models.marketplace_public_listing_card import (
            MarketplacePublicListingCard,  # noqa: PLC0415
        )

        d = dict(src_dict)
        product_category_groups = []
        _product_category_groups = d.pop("productCategoryGroups")
        for product_category_groups_item_data in _product_category_groups:
            product_category_groups_item = MarketplaceHomeCategoryGroup.from_dict(
                product_category_groups_item_data
            )

            product_category_groups.append(product_category_groups_item)

        service_category_groups = []
        _service_category_groups = d.pop("serviceCategoryGroups")
        for service_category_groups_item_data in _service_category_groups:
            service_category_groups_item = MarketplaceHomeCategoryGroup.from_dict(
                service_category_groups_item_data
            )

            service_category_groups.append(service_category_groups_item)

        products = []
        _products = d.pop("products")
        for products_item_data in _products:
            products_item = MarketplacePublicListingCard.from_dict(products_item_data)

            products.append(products_item)

        services = []
        _services = d.pop("services")
        for services_item_data in _services:
            services_item = MarketplacePublicListingCard.from_dict(services_item_data)

            services.append(services_item)

        updated_at = datetime.datetime.fromisoformat(d.pop("updatedAt"))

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

        marketplace_home_response = cls(
            product_category_groups=product_category_groups,
            service_category_groups=service_category_groups,
            products=products,
            services=services,
            updated_at=updated_at,
            content_locale=content_locale,
            available_locales=available_locales,
        )

        marketplace_home_response.additional_properties = d
        return marketplace_home_response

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
