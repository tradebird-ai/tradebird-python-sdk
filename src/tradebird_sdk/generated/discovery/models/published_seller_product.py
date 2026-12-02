from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.published_seller_commercial import PublishedSellerCommercial
    from ..models.published_seller_identifier import PublishedSellerIdentifier


T = TypeVar("T", bound="PublishedSellerProduct")


@_attrs_define
class PublishedSellerProduct:
    """
    Attributes:
        id (UUID):
        name (str):
        commercial (PublishedSellerCommercial):
        product_group_id (UUID | Unset):
        summary (str | Unset):
        description (str | Unset):
        slug (str | Unset):
        category (str | Unset):
        subcategory (str | Unset):
        marketplace_concept_id (UUID | Unset):
        industries (list[str] | Unset):
        certifications (list[str] | Unset):
        lead_time_days (int | Unset):
        capacity_notes (str | Unset):
        brand_name (str | Unset):
        manufacturer_name (str | Unset):
        identifiers (list[PublishedSellerIdentifier] | Unset):
        external_product_id (str | Unset):
        external_url (str | Unset):
        source_kind (str | Unset):
        source_url (str | Unset):
    """

    id: UUID
    name: str
    commercial: PublishedSellerCommercial
    product_group_id: UUID | Unset = UNSET
    summary: str | Unset = UNSET
    description: str | Unset = UNSET
    slug: str | Unset = UNSET
    category: str | Unset = UNSET
    subcategory: str | Unset = UNSET
    marketplace_concept_id: UUID | Unset = UNSET
    industries: list[str] | Unset = UNSET
    certifications: list[str] | Unset = UNSET
    lead_time_days: int | Unset = UNSET
    capacity_notes: str | Unset = UNSET
    brand_name: str | Unset = UNSET
    manufacturer_name: str | Unset = UNSET
    identifiers: list[PublishedSellerIdentifier] | Unset = UNSET
    external_product_id: str | Unset = UNSET
    external_url: str | Unset = UNSET
    source_kind: str | Unset = UNSET
    source_url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        commercial = self.commercial.to_dict()

        product_group_id: str | Unset = UNSET
        if not isinstance(self.product_group_id, Unset):
            product_group_id = str(self.product_group_id)

        summary = self.summary

        description = self.description

        slug = self.slug

        category = self.category

        subcategory = self.subcategory

        marketplace_concept_id: str | Unset = UNSET
        if not isinstance(self.marketplace_concept_id, Unset):
            marketplace_concept_id = str(self.marketplace_concept_id)

        industries: list[str] | Unset = UNSET
        if not isinstance(self.industries, Unset):
            industries = self.industries

        certifications: list[str] | Unset = UNSET
        if not isinstance(self.certifications, Unset):
            certifications = self.certifications

        lead_time_days = self.lead_time_days

        capacity_notes = self.capacity_notes

        brand_name = self.brand_name

        manufacturer_name = self.manufacturer_name

        identifiers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.identifiers, Unset):
            identifiers = []
            for identifiers_item_data in self.identifiers:
                identifiers_item = identifiers_item_data.to_dict()
                identifiers.append(identifiers_item)

        external_product_id = self.external_product_id

        external_url = self.external_url

        source_kind = self.source_kind

        source_url = self.source_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "commercial": commercial,
            }
        )
        if product_group_id is not UNSET:
            field_dict["product_group_id"] = product_group_id
        if summary is not UNSET:
            field_dict["summary"] = summary
        if description is not UNSET:
            field_dict["description"] = description
        if slug is not UNSET:
            field_dict["slug"] = slug
        if category is not UNSET:
            field_dict["category"] = category
        if subcategory is not UNSET:
            field_dict["subcategory"] = subcategory
        if marketplace_concept_id is not UNSET:
            field_dict["marketplace_concept_id"] = marketplace_concept_id
        if industries is not UNSET:
            field_dict["industries"] = industries
        if certifications is not UNSET:
            field_dict["certifications"] = certifications
        if lead_time_days is not UNSET:
            field_dict["lead_time_days"] = lead_time_days
        if capacity_notes is not UNSET:
            field_dict["capacity_notes"] = capacity_notes
        if brand_name is not UNSET:
            field_dict["brand_name"] = brand_name
        if manufacturer_name is not UNSET:
            field_dict["manufacturer_name"] = manufacturer_name
        if identifiers is not UNSET:
            field_dict["identifiers"] = identifiers
        if external_product_id is not UNSET:
            field_dict["external_product_id"] = external_product_id
        if external_url is not UNSET:
            field_dict["external_url"] = external_url
        if source_kind is not UNSET:
            field_dict["source_kind"] = source_kind
        if source_url is not UNSET:
            field_dict["source_url"] = source_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.published_seller_commercial import PublishedSellerCommercial  # noqa: PLC0415
        from ..models.published_seller_identifier import PublishedSellerIdentifier  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        commercial = PublishedSellerCommercial.from_dict(d.pop("commercial"))

        _product_group_id = d.pop("product_group_id", UNSET)
        product_group_id: UUID | Unset
        if isinstance(_product_group_id, Unset):
            product_group_id = UNSET
        else:
            product_group_id = UUID(_product_group_id)

        summary = d.pop("summary", UNSET)

        description = d.pop("description", UNSET)

        slug = d.pop("slug", UNSET)

        category = d.pop("category", UNSET)

        subcategory = d.pop("subcategory", UNSET)

        _marketplace_concept_id = d.pop("marketplace_concept_id", UNSET)
        marketplace_concept_id: UUID | Unset
        if isinstance(_marketplace_concept_id, Unset):
            marketplace_concept_id = UNSET
        else:
            marketplace_concept_id = UUID(_marketplace_concept_id)

        industries = cast(list[str], d.pop("industries", UNSET))

        certifications = cast(list[str], d.pop("certifications", UNSET))

        lead_time_days = d.pop("lead_time_days", UNSET)

        capacity_notes = d.pop("capacity_notes", UNSET)

        brand_name = d.pop("brand_name", UNSET)

        manufacturer_name = d.pop("manufacturer_name", UNSET)

        _identifiers = d.pop("identifiers", UNSET)
        identifiers: list[PublishedSellerIdentifier] | Unset = UNSET
        if _identifiers is not UNSET:
            identifiers = []
            for identifiers_item_data in _identifiers:
                identifiers_item = PublishedSellerIdentifier.from_dict(identifiers_item_data)

                identifiers.append(identifiers_item)

        external_product_id = d.pop("external_product_id", UNSET)

        external_url = d.pop("external_url", UNSET)

        source_kind = d.pop("source_kind", UNSET)

        source_url = d.pop("source_url", UNSET)

        published_seller_product = cls(
            id=id,
            name=name,
            commercial=commercial,
            product_group_id=product_group_id,
            summary=summary,
            description=description,
            slug=slug,
            category=category,
            subcategory=subcategory,
            marketplace_concept_id=marketplace_concept_id,
            industries=industries,
            certifications=certifications,
            lead_time_days=lead_time_days,
            capacity_notes=capacity_notes,
            brand_name=brand_name,
            manufacturer_name=manufacturer_name,
            identifiers=identifiers,
            external_product_id=external_product_id,
            external_url=external_url,
            source_kind=source_kind,
            source_url=source_url,
        )

        published_seller_product.additional_properties = d
        return published_seller_product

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
