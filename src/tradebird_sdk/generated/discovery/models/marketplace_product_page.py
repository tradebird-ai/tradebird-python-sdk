from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.supported_locale import SupportedLocale
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.marketplace_category_breadcrumb import MarketplaceCategoryBreadcrumb
    from ..models.marketplace_product_document import MarketplaceProductDocument
    from ..models.marketplace_product_page_next_action import MarketplaceProductPageNextAction
    from ..models.marketplace_product_seller import MarketplaceProductSeller
    from ..models.published_seller_attribute import PublishedSellerAttribute
    from ..models.published_seller_media import PublishedSellerMedia
    from ..models.published_seller_media_link import PublishedSellerMediaLink
    from ..models.published_seller_product import PublishedSellerProduct
    from ..models.published_seller_product_variant import PublishedSellerProductVariant
    from ..models.published_seller_taxonomy_assignment import PublishedSellerTaxonomyAssignment


T = TypeVar("T", bound="MarketplaceProductPage")


@_attrs_define
class MarketplaceProductPage:
    """
    Attributes:
        canonical_url (str):
        updated_at (datetime.datetime):
        company (MarketplaceProductSeller):
        product (PublishedSellerProduct):
        variants (list[PublishedSellerProductVariant]):
        media (list[PublishedSellerMedia]):
        media_links (list[PublishedSellerMediaLink]):
        taxonomy_assignments (list[PublishedSellerTaxonomyAssignment]):
        attributes (list[PublishedSellerAttribute]):
        breadcrumbs (list[MarketplaceCategoryBreadcrumb]):
        documents (list[MarketplaceProductDocument]):
        next_actions (list[MarketplaceProductPageNextAction]):
        content_locale (SupportedLocale | Unset):
        available_locales (list[SupportedLocale] | Unset):
    """

    canonical_url: str
    updated_at: datetime.datetime
    company: MarketplaceProductSeller
    product: PublishedSellerProduct
    variants: list[PublishedSellerProductVariant]
    media: list[PublishedSellerMedia]
    media_links: list[PublishedSellerMediaLink]
    taxonomy_assignments: list[PublishedSellerTaxonomyAssignment]
    attributes: list[PublishedSellerAttribute]
    breadcrumbs: list[MarketplaceCategoryBreadcrumb]
    documents: list[MarketplaceProductDocument]
    next_actions: list[MarketplaceProductPageNextAction]
    content_locale: SupportedLocale | Unset = UNSET
    available_locales: list[SupportedLocale] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        canonical_url = self.canonical_url

        updated_at = self.updated_at.isoformat()

        company = self.company.to_dict()

        product = self.product.to_dict()

        variants = []
        for variants_item_data in self.variants:
            variants_item = variants_item_data.to_dict()
            variants.append(variants_item)

        media = []
        for media_item_data in self.media:
            media_item = media_item_data.to_dict()
            media.append(media_item)

        media_links = []
        for media_links_item_data in self.media_links:
            media_links_item = media_links_item_data.to_dict()
            media_links.append(media_links_item)

        taxonomy_assignments = []
        for taxonomy_assignments_item_data in self.taxonomy_assignments:
            taxonomy_assignments_item = taxonomy_assignments_item_data.to_dict()
            taxonomy_assignments.append(taxonomy_assignments_item)

        attributes = []
        for attributes_item_data in self.attributes:
            attributes_item = attributes_item_data.to_dict()
            attributes.append(attributes_item)

        breadcrumbs = []
        for breadcrumbs_item_data in self.breadcrumbs:
            breadcrumbs_item = breadcrumbs_item_data.to_dict()
            breadcrumbs.append(breadcrumbs_item)

        documents = []
        for documents_item_data in self.documents:
            documents_item = documents_item_data.to_dict()
            documents.append(documents_item)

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
                "canonicalUrl": canonical_url,
                "updatedAt": updated_at,
                "company": company,
                "product": product,
                "variants": variants,
                "media": media,
                "mediaLinks": media_links,
                "taxonomyAssignments": taxonomy_assignments,
                "attributes": attributes,
                "breadcrumbs": breadcrumbs,
                "documents": documents,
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
        from ..models.marketplace_category_breadcrumb import (
            MarketplaceCategoryBreadcrumb,  # noqa: PLC0415
        )
        from ..models.marketplace_product_document import (
            MarketplaceProductDocument,  # noqa: PLC0415
        )
        from ..models.marketplace_product_page_next_action import (
            MarketplaceProductPageNextAction,  # noqa: PLC0415
        )
        from ..models.marketplace_product_seller import MarketplaceProductSeller  # noqa: PLC0415
        from ..models.published_seller_attribute import PublishedSellerAttribute  # noqa: PLC0415
        from ..models.published_seller_media import PublishedSellerMedia  # noqa: PLC0415
        from ..models.published_seller_media_link import PublishedSellerMediaLink  # noqa: PLC0415
        from ..models.published_seller_product import PublishedSellerProduct  # noqa: PLC0415
        from ..models.published_seller_product_variant import (
            PublishedSellerProductVariant,  # noqa: PLC0415
        )
        from ..models.published_seller_taxonomy_assignment import (
            PublishedSellerTaxonomyAssignment,  # noqa: PLC0415
        )

        d = dict(src_dict)
        canonical_url = d.pop("canonicalUrl")

        updated_at = datetime.datetime.fromisoformat(d.pop("updatedAt"))

        company = MarketplaceProductSeller.from_dict(d.pop("company"))

        product = PublishedSellerProduct.from_dict(d.pop("product"))

        variants = []
        _variants = d.pop("variants")
        for variants_item_data in _variants:
            variants_item = PublishedSellerProductVariant.from_dict(variants_item_data)

            variants.append(variants_item)

        media = []
        _media = d.pop("media")
        for media_item_data in _media:
            media_item = PublishedSellerMedia.from_dict(media_item_data)

            media.append(media_item)

        media_links = []
        _media_links = d.pop("mediaLinks")
        for media_links_item_data in _media_links:
            media_links_item = PublishedSellerMediaLink.from_dict(media_links_item_data)

            media_links.append(media_links_item)

        taxonomy_assignments = []
        _taxonomy_assignments = d.pop("taxonomyAssignments")
        for taxonomy_assignments_item_data in _taxonomy_assignments:
            taxonomy_assignments_item = PublishedSellerTaxonomyAssignment.from_dict(
                taxonomy_assignments_item_data
            )

            taxonomy_assignments.append(taxonomy_assignments_item)

        attributes = []
        _attributes = d.pop("attributes")
        for attributes_item_data in _attributes:
            attributes_item = PublishedSellerAttribute.from_dict(attributes_item_data)

            attributes.append(attributes_item)

        breadcrumbs = []
        _breadcrumbs = d.pop("breadcrumbs")
        for breadcrumbs_item_data in _breadcrumbs:
            breadcrumbs_item = MarketplaceCategoryBreadcrumb.from_dict(breadcrumbs_item_data)

            breadcrumbs.append(breadcrumbs_item)

        documents = []
        _documents = d.pop("documents")
        for documents_item_data in _documents:
            documents_item = MarketplaceProductDocument.from_dict(documents_item_data)

            documents.append(documents_item)

        next_actions = []
        _next_actions = d.pop("nextActions")
        for next_actions_item_data in _next_actions:
            next_actions_item = MarketplaceProductPageNextAction.from_dict(next_actions_item_data)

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

        marketplace_product_page = cls(
            canonical_url=canonical_url,
            updated_at=updated_at,
            company=company,
            product=product,
            variants=variants,
            media=media,
            media_links=media_links,
            taxonomy_assignments=taxonomy_assignments,
            attributes=attributes,
            breadcrumbs=breadcrumbs,
            documents=documents,
            next_actions=next_actions,
            content_locale=content_locale,
            available_locales=available_locales,
        )

        marketplace_product_page.additional_properties = d
        return marketplace_product_page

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
