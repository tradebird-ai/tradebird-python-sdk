from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.published_seller_profile_snapshot_object import PublishedSellerProfileSnapshotObject
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.published_seller_attribute import PublishedSellerAttribute
    from ..models.published_seller_media import PublishedSellerMedia
    from ..models.published_seller_media_link import PublishedSellerMediaLink
    from ..models.published_seller_product import PublishedSellerProduct
    from ..models.published_seller_product_group import PublishedSellerProductGroup
    from ..models.published_seller_product_variant import PublishedSellerProductVariant
    from ..models.published_seller_profile import PublishedSellerProfile
    from ..models.published_seller_profile_area import PublishedSellerProfileArea
    from ..models.published_seller_proof import PublishedSellerProof
    from ..models.published_seller_service import PublishedSellerService
    from ..models.published_seller_taxonomy_assignment import PublishedSellerTaxonomyAssignment


T = TypeVar("T", bound="PublishedSellerProfileSnapshot")


@_attrs_define
class PublishedSellerProfileSnapshot:
    """
    Attributes:
        object_ (PublishedSellerProfileSnapshotObject):
        schema_version (int):
        publication_id (UUID):
        marketplace_company_id (UUID):
        published_at (datetime.datetime):
        profile (PublishedSellerProfile):
        profile_areas (list[PublishedSellerProfileArea]):
        product_groups (list[PublishedSellerProductGroup]):
        products (list[PublishedSellerProduct]):
        product_variants (list[PublishedSellerProductVariant]):
        services (list[PublishedSellerService]):
        proof (list[PublishedSellerProof]):
        media (list[PublishedSellerMedia]):
        media_links (list[PublishedSellerMediaLink]):
        taxonomy_assignments (list[PublishedSellerTaxonomyAssignment]):
        attributes (list[PublishedSellerAttribute]):
        public_url (str | Unset):
    """

    object_: PublishedSellerProfileSnapshotObject
    schema_version: int
    publication_id: UUID
    marketplace_company_id: UUID
    published_at: datetime.datetime
    profile: PublishedSellerProfile
    profile_areas: list[PublishedSellerProfileArea]
    product_groups: list[PublishedSellerProductGroup]
    products: list[PublishedSellerProduct]
    product_variants: list[PublishedSellerProductVariant]
    services: list[PublishedSellerService]
    proof: list[PublishedSellerProof]
    media: list[PublishedSellerMedia]
    media_links: list[PublishedSellerMediaLink]
    taxonomy_assignments: list[PublishedSellerTaxonomyAssignment]
    attributes: list[PublishedSellerAttribute]
    public_url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        schema_version = self.schema_version

        publication_id = str(self.publication_id)

        marketplace_company_id = str(self.marketplace_company_id)

        published_at = self.published_at.isoformat()

        profile = self.profile.to_dict()

        profile_areas = []
        for profile_areas_item_data in self.profile_areas:
            profile_areas_item = profile_areas_item_data.to_dict()
            profile_areas.append(profile_areas_item)

        product_groups = []
        for product_groups_item_data in self.product_groups:
            product_groups_item = product_groups_item_data.to_dict()
            product_groups.append(product_groups_item)

        products = []
        for products_item_data in self.products:
            products_item = products_item_data.to_dict()
            products.append(products_item)

        product_variants = []
        for product_variants_item_data in self.product_variants:
            product_variants_item = product_variants_item_data.to_dict()
            product_variants.append(product_variants_item)

        services = []
        for services_item_data in self.services:
            services_item = services_item_data.to_dict()
            services.append(services_item)

        proof = []
        for proof_item_data in self.proof:
            proof_item = proof_item_data.to_dict()
            proof.append(proof_item)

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

        public_url = self.public_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "schema_version": schema_version,
                "publication_id": publication_id,
                "marketplace_company_id": marketplace_company_id,
                "published_at": published_at,
                "profile": profile,
                "profile_areas": profile_areas,
                "product_groups": product_groups,
                "products": products,
                "product_variants": product_variants,
                "services": services,
                "proof": proof,
                "media": media,
                "media_links": media_links,
                "taxonomy_assignments": taxonomy_assignments,
                "attributes": attributes,
            }
        )
        if public_url is not UNSET:
            field_dict["public_url"] = public_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.published_seller_attribute import PublishedSellerAttribute  # noqa: PLC0415
        from ..models.published_seller_media import PublishedSellerMedia  # noqa: PLC0415
        from ..models.published_seller_media_link import PublishedSellerMediaLink  # noqa: PLC0415
        from ..models.published_seller_product import PublishedSellerProduct  # noqa: PLC0415
        from ..models.published_seller_product_group import (
            PublishedSellerProductGroup,  # noqa: PLC0415
        )
        from ..models.published_seller_product_variant import (
            PublishedSellerProductVariant,  # noqa: PLC0415
        )
        from ..models.published_seller_profile import PublishedSellerProfile  # noqa: PLC0415
        from ..models.published_seller_profile_area import (
            PublishedSellerProfileArea,  # noqa: PLC0415
        )
        from ..models.published_seller_proof import PublishedSellerProof  # noqa: PLC0415
        from ..models.published_seller_service import PublishedSellerService  # noqa: PLC0415
        from ..models.published_seller_taxonomy_assignment import (
            PublishedSellerTaxonomyAssignment,  # noqa: PLC0415
        )

        d = dict(src_dict)
        object_ = PublishedSellerProfileSnapshotObject(d.pop("object"))

        schema_version = d.pop("schema_version")

        publication_id = UUID(d.pop("publication_id"))

        marketplace_company_id = UUID(d.pop("marketplace_company_id"))

        published_at = datetime.datetime.fromisoformat(d.pop("published_at"))

        profile = PublishedSellerProfile.from_dict(d.pop("profile"))

        profile_areas = []
        _profile_areas = d.pop("profile_areas")
        for profile_areas_item_data in _profile_areas:
            profile_areas_item = PublishedSellerProfileArea.from_dict(profile_areas_item_data)

            profile_areas.append(profile_areas_item)

        product_groups = []
        _product_groups = d.pop("product_groups")
        for product_groups_item_data in _product_groups:
            product_groups_item = PublishedSellerProductGroup.from_dict(product_groups_item_data)

            product_groups.append(product_groups_item)

        products = []
        _products = d.pop("products")
        for products_item_data in _products:
            products_item = PublishedSellerProduct.from_dict(products_item_data)

            products.append(products_item)

        product_variants = []
        _product_variants = d.pop("product_variants")
        for product_variants_item_data in _product_variants:
            product_variants_item = PublishedSellerProductVariant.from_dict(
                product_variants_item_data
            )

            product_variants.append(product_variants_item)

        services = []
        _services = d.pop("services")
        for services_item_data in _services:
            services_item = PublishedSellerService.from_dict(services_item_data)

            services.append(services_item)

        proof = []
        _proof = d.pop("proof")
        for proof_item_data in _proof:
            proof_item = PublishedSellerProof.from_dict(proof_item_data)

            proof.append(proof_item)

        media = []
        _media = d.pop("media")
        for media_item_data in _media:
            media_item = PublishedSellerMedia.from_dict(media_item_data)

            media.append(media_item)

        media_links = []
        _media_links = d.pop("media_links")
        for media_links_item_data in _media_links:
            media_links_item = PublishedSellerMediaLink.from_dict(media_links_item_data)

            media_links.append(media_links_item)

        taxonomy_assignments = []
        _taxonomy_assignments = d.pop("taxonomy_assignments")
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

        public_url = d.pop("public_url", UNSET)

        published_seller_profile_snapshot = cls(
            object_=object_,
            schema_version=schema_version,
            publication_id=publication_id,
            marketplace_company_id=marketplace_company_id,
            published_at=published_at,
            profile=profile,
            profile_areas=profile_areas,
            product_groups=product_groups,
            products=products,
            product_variants=product_variants,
            services=services,
            proof=proof,
            media=media,
            media_links=media_links,
            taxonomy_assignments=taxonomy_assignments,
            attributes=attributes,
            public_url=public_url,
        )

        published_seller_profile_snapshot.additional_properties = d
        return published_seller_profile_snapshot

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
