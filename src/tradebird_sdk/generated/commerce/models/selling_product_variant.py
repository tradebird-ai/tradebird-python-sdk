from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.seller_price_visibility import SellerPriceVisibility
from ..models.selling_product_status import SellingProductStatus
from ..models.selling_product_variant_object import SellingProductVariantObject
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.selling_product_variant_attributes import SellingProductVariantAttributes
    from ..models.selling_product_variant_extensions import SellingProductVariantExtensions


T = TypeVar("T", bound="SellingProductVariant")


@_attrs_define
class SellingProductVariant:
    """
    Attributes:
        object_ (SellingProductVariantObject):
        id (UUID):
        product_id (UUID):
        name (str):
        sku (str):
        summary (str):
        attributes (SellingProductVariantAttributes):
        price_visibility (SellerPriceVisibility):
        currency_code (str):
        pricing_note (str):
        status (SellingProductStatus):
        sort_order (int):
        extensions (SellingProductVariantExtensions):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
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
    """

    object_: SellingProductVariantObject
    id: UUID
    product_id: UUID
    name: str
    sku: str
    summary: str
    attributes: SellingProductVariantAttributes
    price_visibility: SellerPriceVisibility
    currency_code: str
    pricing_note: str
    status: SellingProductStatus
    sort_order: int
    extensions: SellingProductVariantExtensions
    created_at: datetime.datetime
    updated_at: datetime.datetime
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
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        id = str(self.id)

        product_id = str(self.product_id)

        name = self.name

        sku = self.sku

        summary = self.summary

        attributes = self.attributes.to_dict()

        price_visibility = self.price_visibility.value

        currency_code = self.currency_code

        pricing_note = self.pricing_note

        status = self.status.value

        sort_order = self.sort_order

        extensions = self.extensions.to_dict()

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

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

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "product_id": product_id,
                "name": name,
                "sku": sku,
                "summary": summary,
                "attributes": attributes,
                "price_visibility": price_visibility,
                "currency_code": currency_code,
                "pricing_note": pricing_note,
                "status": status,
                "sort_order": sort_order,
                "extensions": extensions,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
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

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.selling_product_variant_attributes import (
            SellingProductVariantAttributes,  # noqa: PLC0415
        )
        from ..models.selling_product_variant_extensions import (
            SellingProductVariantExtensions,  # noqa: PLC0415
        )

        d = dict(src_dict)
        object_ = SellingProductVariantObject(d.pop("object"))

        id = UUID(d.pop("id"))

        product_id = UUID(d.pop("product_id"))

        name = d.pop("name")

        sku = d.pop("sku")

        summary = d.pop("summary")

        attributes = SellingProductVariantAttributes.from_dict(d.pop("attributes"))

        price_visibility = SellerPriceVisibility(d.pop("price_visibility"))

        currency_code = d.pop("currency_code")

        pricing_note = d.pop("pricing_note")

        status = SellingProductStatus(d.pop("status"))

        sort_order = d.pop("sort_order")

        extensions = SellingProductVariantExtensions.from_dict(d.pop("extensions"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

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

        selling_product_variant = cls(
            object_=object_,
            id=id,
            product_id=product_id,
            name=name,
            sku=sku,
            summary=summary,
            attributes=attributes,
            price_visibility=price_visibility,
            currency_code=currency_code,
            pricing_note=pricing_note,
            status=status,
            sort_order=sort_order,
            extensions=extensions,
            created_at=created_at,
            updated_at=updated_at,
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
        )

        selling_product_variant.additional_properties = d
        return selling_product_variant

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
