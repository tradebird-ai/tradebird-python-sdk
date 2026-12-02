from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.seller_offering_source_kind import SellerOfferingSourceKind
from ..models.seller_price_visibility import SellerPriceVisibility
from ..models.selling_product_status import SellingProductStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.update_selling_product_request_extensions import (
        UpdateSellingProductRequestExtensions,
    )


T = TypeVar("T", bound="UpdateSellingProductRequest")


@_attrs_define
class UpdateSellingProductRequest:
    """
    Attributes:
        name (str | Unset):
        product_group_id (None | Unset | UUID):
        summary (str | Unset):
        description (str | Unset):
        slug (str | Unset):
        category (str | Unset):
        subcategory (str | Unset):
        marketplace_concept_id (None | Unset | UUID):
        industries (list[str] | Unset):
        lead_time_days (int | None | Unset):
        price_visibility (SellerPriceVisibility | Unset):
        currency_code (str | Unset):
        price_amount_minor (int | None | Unset):
        price_min_amount_minor (int | None | Unset):
        price_max_amount_minor (int | None | Unset):
        sold_quantity_value (float | None | Unset):
        sold_unit_code (None | str | Unset):
        price_base_quantity_value (float | None | Unset):
        price_base_unit_code (None | str | Unset):
        min_order_quantity_value (float | None | Unset):
        min_order_unit_code (None | str | Unset):
        pricing_note (str | Unset):
        capacity_notes (str | Unset):
        certifications (list[str] | Unset):
        status (SellingProductStatus | Unset):
        external_product_id (str | Unset):
        external_url (str | Unset):
        source_kind (SellerOfferingSourceKind | Unset):
        source_url (str | Unset):
        extensions (UpdateSellingProductRequestExtensions | Unset):
    """

    name: str | Unset = UNSET
    product_group_id: None | Unset | UUID = UNSET
    summary: str | Unset = UNSET
    description: str | Unset = UNSET
    slug: str | Unset = UNSET
    category: str | Unset = UNSET
    subcategory: str | Unset = UNSET
    marketplace_concept_id: None | Unset | UUID = UNSET
    industries: list[str] | Unset = UNSET
    lead_time_days: int | None | Unset = UNSET
    price_visibility: SellerPriceVisibility | Unset = UNSET
    currency_code: str | Unset = UNSET
    price_amount_minor: int | None | Unset = UNSET
    price_min_amount_minor: int | None | Unset = UNSET
    price_max_amount_minor: int | None | Unset = UNSET
    sold_quantity_value: float | None | Unset = UNSET
    sold_unit_code: None | str | Unset = UNSET
    price_base_quantity_value: float | None | Unset = UNSET
    price_base_unit_code: None | str | Unset = UNSET
    min_order_quantity_value: float | None | Unset = UNSET
    min_order_unit_code: None | str | Unset = UNSET
    pricing_note: str | Unset = UNSET
    capacity_notes: str | Unset = UNSET
    certifications: list[str] | Unset = UNSET
    status: SellingProductStatus | Unset = UNSET
    external_product_id: str | Unset = UNSET
    external_url: str | Unset = UNSET
    source_kind: SellerOfferingSourceKind | Unset = UNSET
    source_url: str | Unset = UNSET
    extensions: UpdateSellingProductRequestExtensions | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        product_group_id: None | str | Unset
        if isinstance(self.product_group_id, Unset):
            product_group_id = UNSET
        elif isinstance(self.product_group_id, UUID):
            product_group_id = str(self.product_group_id)
        else:
            product_group_id = self.product_group_id

        summary = self.summary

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

        industries: list[str] | Unset = UNSET
        if not isinstance(self.industries, Unset):
            industries = self.industries

        lead_time_days: int | None | Unset
        if isinstance(self.lead_time_days, Unset):
            lead_time_days = UNSET
        else:
            lead_time_days = self.lead_time_days

        price_visibility: str | Unset = UNSET
        if not isinstance(self.price_visibility, Unset):
            price_visibility = self.price_visibility.value

        currency_code = self.currency_code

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

        pricing_note = self.pricing_note

        capacity_notes = self.capacity_notes

        certifications: list[str] | Unset = UNSET
        if not isinstance(self.certifications, Unset):
            certifications = self.certifications

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        external_product_id = self.external_product_id

        external_url = self.external_url

        source_kind: str | Unset = UNSET
        if not isinstance(self.source_kind, Unset):
            source_kind = self.source_kind.value

        source_url = self.source_url

        extensions: dict[str, Any] | Unset = UNSET
        if not isinstance(self.extensions, Unset):
            extensions = self.extensions.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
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
        if lead_time_days is not UNSET:
            field_dict["lead_time_days"] = lead_time_days
        if price_visibility is not UNSET:
            field_dict["price_visibility"] = price_visibility
        if currency_code is not UNSET:
            field_dict["currency_code"] = currency_code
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
        if pricing_note is not UNSET:
            field_dict["pricing_note"] = pricing_note
        if capacity_notes is not UNSET:
            field_dict["capacity_notes"] = capacity_notes
        if certifications is not UNSET:
            field_dict["certifications"] = certifications
        if status is not UNSET:
            field_dict["status"] = status
        if external_product_id is not UNSET:
            field_dict["external_product_id"] = external_product_id
        if external_url is not UNSET:
            field_dict["external_url"] = external_url
        if source_kind is not UNSET:
            field_dict["source_kind"] = source_kind
        if source_url is not UNSET:
            field_dict["source_url"] = source_url
        if extensions is not UNSET:
            field_dict["extensions"] = extensions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_selling_product_request_extensions import (
            UpdateSellingProductRequestExtensions,  # noqa: PLC0415
        )

        d = dict(src_dict)
        name = d.pop("name", UNSET)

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

        summary = d.pop("summary", UNSET)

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

        industries = cast(list[str], d.pop("industries", UNSET))

        def _parse_lead_time_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        lead_time_days = _parse_lead_time_days(d.pop("lead_time_days", UNSET))

        _price_visibility = d.pop("price_visibility", UNSET)
        price_visibility: SellerPriceVisibility | Unset
        if isinstance(_price_visibility, Unset):
            price_visibility = UNSET
        else:
            price_visibility = SellerPriceVisibility(_price_visibility)

        currency_code = d.pop("currency_code", UNSET)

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

        pricing_note = d.pop("pricing_note", UNSET)

        capacity_notes = d.pop("capacity_notes", UNSET)

        certifications = cast(list[str], d.pop("certifications", UNSET))

        _status = d.pop("status", UNSET)
        status: SellingProductStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = SellingProductStatus(_status)

        external_product_id = d.pop("external_product_id", UNSET)

        external_url = d.pop("external_url", UNSET)

        _source_kind = d.pop("source_kind", UNSET)
        source_kind: SellerOfferingSourceKind | Unset
        if isinstance(_source_kind, Unset):
            source_kind = UNSET
        else:
            source_kind = SellerOfferingSourceKind(_source_kind)

        source_url = d.pop("source_url", UNSET)

        _extensions = d.pop("extensions", UNSET)
        extensions: UpdateSellingProductRequestExtensions | Unset
        if isinstance(_extensions, Unset):
            extensions = UNSET
        else:
            extensions = UpdateSellingProductRequestExtensions.from_dict(_extensions)

        update_selling_product_request = cls(
            name=name,
            product_group_id=product_group_id,
            summary=summary,
            description=description,
            slug=slug,
            category=category,
            subcategory=subcategory,
            marketplace_concept_id=marketplace_concept_id,
            industries=industries,
            lead_time_days=lead_time_days,
            price_visibility=price_visibility,
            currency_code=currency_code,
            price_amount_minor=price_amount_minor,
            price_min_amount_minor=price_min_amount_minor,
            price_max_amount_minor=price_max_amount_minor,
            sold_quantity_value=sold_quantity_value,
            sold_unit_code=sold_unit_code,
            price_base_quantity_value=price_base_quantity_value,
            price_base_unit_code=price_base_unit_code,
            min_order_quantity_value=min_order_quantity_value,
            min_order_unit_code=min_order_unit_code,
            pricing_note=pricing_note,
            capacity_notes=capacity_notes,
            certifications=certifications,
            status=status,
            external_product_id=external_product_id,
            external_url=external_url,
            source_kind=source_kind,
            source_url=source_url,
            extensions=extensions,
        )

        update_selling_product_request.additional_properties = d
        return update_selling_product_request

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
