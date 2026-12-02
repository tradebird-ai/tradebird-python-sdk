from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.seller_offering_source_kind import SellerOfferingSourceKind
from ..models.seller_price_visibility import SellerPriceVisibility
from ..models.selling_product_object import SellingProductObject
from ..models.selling_product_status import SellingProductStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.published_seller_identifier import PublishedSellerIdentifier
    from ..models.selling_product_extensions import SellingProductExtensions


T = TypeVar("T", bound="SellingProduct")


@_attrs_define
class SellingProduct:
    """
    Attributes:
        object_ (SellingProductObject):
        id (UUID):
        name (str):
        summary (str):
        industries (list[str]):
        price_visibility (SellerPriceVisibility):
        currency_code (str):
        pricing_note (str):
        certifications (list[str]):
        status (SellingProductStatus):
        source_kind (SellerOfferingSourceKind):
        source_url (str):
        extensions (SellingProductExtensions):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        product_group_id (None | Unset | UUID):
        description (str | Unset):
        slug (str | Unset):
        category (str | Unset):
        subcategory (str | Unset):
        marketplace_concept_id (None | Unset | UUID):
        lead_time_days (int | None | Unset):
        price_amount_minor (int | None | Unset):
        price_min_amount_minor (int | None | Unset):
        price_max_amount_minor (int | None | Unset):
        sold_quantity_value (float | None | Unset):
        sold_unit_code (None | str | Unset):
        price_base_quantity_value (float | None | Unset):
        price_base_unit_code (None | str | Unset):
        min_order_quantity_value (float | None | Unset):
        min_order_unit_code (None | str | Unset):
        capacity_notes (str | Unset):
        brand_name (str | Unset):
        manufacturer_name (str | Unset):
        identifiers (list[PublishedSellerIdentifier] | Unset):
        external_product_id (str | Unset):
        external_url (str | Unset):
    """

    object_: SellingProductObject
    id: UUID
    name: str
    summary: str
    industries: list[str]
    price_visibility: SellerPriceVisibility
    currency_code: str
    pricing_note: str
    certifications: list[str]
    status: SellingProductStatus
    source_kind: SellerOfferingSourceKind
    source_url: str
    extensions: SellingProductExtensions
    created_at: datetime.datetime
    updated_at: datetime.datetime
    product_group_id: None | Unset | UUID = UNSET
    description: str | Unset = UNSET
    slug: str | Unset = UNSET
    category: str | Unset = UNSET
    subcategory: str | Unset = UNSET
    marketplace_concept_id: None | Unset | UUID = UNSET
    lead_time_days: int | None | Unset = UNSET
    price_amount_minor: int | None | Unset = UNSET
    price_min_amount_minor: int | None | Unset = UNSET
    price_max_amount_minor: int | None | Unset = UNSET
    sold_quantity_value: float | None | Unset = UNSET
    sold_unit_code: None | str | Unset = UNSET
    price_base_quantity_value: float | None | Unset = UNSET
    price_base_unit_code: None | str | Unset = UNSET
    min_order_quantity_value: float | None | Unset = UNSET
    min_order_unit_code: None | str | Unset = UNSET
    capacity_notes: str | Unset = UNSET
    brand_name: str | Unset = UNSET
    manufacturer_name: str | Unset = UNSET
    identifiers: list[PublishedSellerIdentifier] | Unset = UNSET
    external_product_id: str | Unset = UNSET
    external_url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        id = str(self.id)

        name = self.name

        summary = self.summary

        industries = self.industries

        price_visibility = self.price_visibility.value

        currency_code = self.currency_code

        pricing_note = self.pricing_note

        certifications = self.certifications

        status = self.status.value

        source_kind = self.source_kind.value

        source_url = self.source_url

        extensions = self.extensions.to_dict()

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        product_group_id: None | str | Unset
        if isinstance(self.product_group_id, Unset):
            product_group_id = UNSET
        elif isinstance(self.product_group_id, UUID):
            product_group_id = str(self.product_group_id)
        else:
            product_group_id = self.product_group_id

        description = self.description

        slug = self.slug

        category = self.category

        subcategory = self.subcategory

        marketplace_concept_id: None | str | Unset
        if isinstance(self.marketplace_concept_id, Unset):
            marketplace_concept_id = UNSET
        elif isinstance(self.marketplace_concept_id, UUID):
            marketplace_concept_id = str(self.marketplace_concept_id)
        else:
            marketplace_concept_id = self.marketplace_concept_id

        lead_time_days: int | None | Unset
        if isinstance(self.lead_time_days, Unset):
            lead_time_days = UNSET
        else:
            lead_time_days = self.lead_time_days

        price_amount_minor: int | None | Unset
        if isinstance(self.price_amount_minor, Unset):
            price_amount_minor = UNSET
        else:
            price_amount_minor = self.price_amount_minor

        price_min_amount_minor: int | None | Unset
        if isinstance(self.price_min_amount_minor, Unset):
            price_min_amount_minor = UNSET
        else:
            price_min_amount_minor = self.price_min_amount_minor

        price_max_amount_minor: int | None | Unset
        if isinstance(self.price_max_amount_minor, Unset):
            price_max_amount_minor = UNSET
        else:
            price_max_amount_minor = self.price_max_amount_minor

        sold_quantity_value: float | None | Unset
        if isinstance(self.sold_quantity_value, Unset):
            sold_quantity_value = UNSET
        else:
            sold_quantity_value = self.sold_quantity_value

        sold_unit_code: None | str | Unset
        if isinstance(self.sold_unit_code, Unset):
            sold_unit_code = UNSET
        else:
            sold_unit_code = self.sold_unit_code

        price_base_quantity_value: float | None | Unset
        if isinstance(self.price_base_quantity_value, Unset):
            price_base_quantity_value = UNSET
        else:
            price_base_quantity_value = self.price_base_quantity_value

        price_base_unit_code: None | str | Unset
        if isinstance(self.price_base_unit_code, Unset):
            price_base_unit_code = UNSET
        else:
            price_base_unit_code = self.price_base_unit_code

        min_order_quantity_value: float | None | Unset
        if isinstance(self.min_order_quantity_value, Unset):
            min_order_quantity_value = UNSET
        else:
            min_order_quantity_value = self.min_order_quantity_value

        min_order_unit_code: None | str | Unset
        if isinstance(self.min_order_unit_code, Unset):
            min_order_unit_code = UNSET
        else:
            min_order_unit_code = self.min_order_unit_code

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

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "name": name,
                "summary": summary,
                "industries": industries,
                "price_visibility": price_visibility,
                "currency_code": currency_code,
                "pricing_note": pricing_note,
                "certifications": certifications,
                "status": status,
                "source_kind": source_kind,
                "source_url": source_url,
                "extensions": extensions,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if product_group_id is not UNSET:
            field_dict["product_group_id"] = product_group_id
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
        if lead_time_days is not UNSET:
            field_dict["lead_time_days"] = lead_time_days
        if price_amount_minor is not UNSET:
            field_dict["price_amount_minor"] = price_amount_minor
        if price_min_amount_minor is not UNSET:
            field_dict["price_min_amount_minor"] = price_min_amount_minor
        if price_max_amount_minor is not UNSET:
            field_dict["price_max_amount_minor"] = price_max_amount_minor
        if sold_quantity_value is not UNSET:
            field_dict["sold_quantity_value"] = sold_quantity_value
        if sold_unit_code is not UNSET:
            field_dict["sold_unit_code"] = sold_unit_code
        if price_base_quantity_value is not UNSET:
            field_dict["price_base_quantity_value"] = price_base_quantity_value
        if price_base_unit_code is not UNSET:
            field_dict["price_base_unit_code"] = price_base_unit_code
        if min_order_quantity_value is not UNSET:
            field_dict["min_order_quantity_value"] = min_order_quantity_value
        if min_order_unit_code is not UNSET:
            field_dict["min_order_unit_code"] = min_order_unit_code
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

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.published_seller_identifier import PublishedSellerIdentifier  # noqa: PLC0415
        from ..models.selling_product_extensions import SellingProductExtensions  # noqa: PLC0415

        d = dict(src_dict)
        object_ = SellingProductObject(d.pop("object"))

        id = UUID(d.pop("id"))

        name = d.pop("name")

        summary = d.pop("summary")

        industries = cast(list[str], d.pop("industries"))

        price_visibility = SellerPriceVisibility(d.pop("price_visibility"))

        currency_code = d.pop("currency_code")

        pricing_note = d.pop("pricing_note")

        certifications = cast(list[str], d.pop("certifications"))

        status = SellingProductStatus(d.pop("status"))

        source_kind = SellerOfferingSourceKind(d.pop("source_kind"))

        source_url = d.pop("source_url")

        extensions = SellingProductExtensions.from_dict(d.pop("extensions"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_product_group_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                product_group_id_type_0 = UUID(data)

                return product_group_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        product_group_id = _parse_product_group_id(d.pop("product_group_id", UNSET))

        description = d.pop("description", UNSET)

        slug = d.pop("slug", UNSET)

        category = d.pop("category", UNSET)

        subcategory = d.pop("subcategory", UNSET)

        def _parse_marketplace_concept_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                marketplace_concept_id_type_0 = UUID(data)

                return marketplace_concept_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        marketplace_concept_id = _parse_marketplace_concept_id(
            d.pop("marketplace_concept_id", UNSET)
        )

        def _parse_lead_time_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        lead_time_days = _parse_lead_time_days(d.pop("lead_time_days", UNSET))

        def _parse_price_amount_minor(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        price_amount_minor = _parse_price_amount_minor(d.pop("price_amount_minor", UNSET))

        def _parse_price_min_amount_minor(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        price_min_amount_minor = _parse_price_min_amount_minor(
            d.pop("price_min_amount_minor", UNSET)
        )

        def _parse_price_max_amount_minor(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        price_max_amount_minor = _parse_price_max_amount_minor(
            d.pop("price_max_amount_minor", UNSET)
        )

        def _parse_sold_quantity_value(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        sold_quantity_value = _parse_sold_quantity_value(d.pop("sold_quantity_value", UNSET))

        def _parse_sold_unit_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sold_unit_code = _parse_sold_unit_code(d.pop("sold_unit_code", UNSET))

        def _parse_price_base_quantity_value(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price_base_quantity_value = _parse_price_base_quantity_value(
            d.pop("price_base_quantity_value", UNSET)
        )

        def _parse_price_base_unit_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        price_base_unit_code = _parse_price_base_unit_code(d.pop("price_base_unit_code", UNSET))

        def _parse_min_order_quantity_value(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        min_order_quantity_value = _parse_min_order_quantity_value(
            d.pop("min_order_quantity_value", UNSET)
        )

        def _parse_min_order_unit_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        min_order_unit_code = _parse_min_order_unit_code(d.pop("min_order_unit_code", UNSET))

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

        selling_product = cls(
            object_=object_,
            id=id,
            name=name,
            summary=summary,
            industries=industries,
            price_visibility=price_visibility,
            currency_code=currency_code,
            pricing_note=pricing_note,
            certifications=certifications,
            status=status,
            source_kind=source_kind,
            source_url=source_url,
            extensions=extensions,
            created_at=created_at,
            updated_at=updated_at,
            product_group_id=product_group_id,
            description=description,
            slug=slug,
            category=category,
            subcategory=subcategory,
            marketplace_concept_id=marketplace_concept_id,
            lead_time_days=lead_time_days,
            price_amount_minor=price_amount_minor,
            price_min_amount_minor=price_min_amount_minor,
            price_max_amount_minor=price_max_amount_minor,
            sold_quantity_value=sold_quantity_value,
            sold_unit_code=sold_unit_code,
            price_base_quantity_value=price_base_quantity_value,
            price_base_unit_code=price_base_unit_code,
            min_order_quantity_value=min_order_quantity_value,
            min_order_unit_code=min_order_unit_code,
            capacity_notes=capacity_notes,
            brand_name=brand_name,
            manufacturer_name=manufacturer_name,
            identifiers=identifiers,
            external_product_id=external_product_id,
            external_url=external_url,
        )

        selling_product.additional_properties = d
        return selling_product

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
