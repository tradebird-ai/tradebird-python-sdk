from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.seller_price_visibility import SellerPriceVisibility
from ..models.selling_product_status import SellingProductStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.update_selling_product_variant_request_attributes import (
        UpdateSellingProductVariantRequestAttributes,
    )
    from ..models.update_selling_product_variant_request_extensions import (
        UpdateSellingProductVariantRequestExtensions,
    )


T = TypeVar("T", bound="UpdateSellingProductVariantRequest")


@_attrs_define
class UpdateSellingProductVariantRequest:
    """
    Attributes:
        name (str | Unset):
        sku (str | Unset):
        summary (str | Unset):
        attributes (UpdateSellingProductVariantRequestAttributes | Unset):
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
        status (SellingProductStatus | Unset):
        sort_order (int | Unset):
        extensions (UpdateSellingProductVariantRequestExtensions | Unset):
    """

    name: str | Unset = UNSET
    sku: str | Unset = UNSET
    summary: str | Unset = UNSET
    attributes: UpdateSellingProductVariantRequestAttributes | Unset = UNSET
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
    status: SellingProductStatus | Unset = UNSET
    sort_order: int | Unset = UNSET
    extensions: UpdateSellingProductVariantRequestExtensions | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        sku = self.sku

        summary = self.summary

        attributes: dict[str, Any] | Unset = UNSET
        if not isinstance(self.attributes, Unset):
            attributes = self.attributes.to_dict()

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

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        sort_order = self.sort_order

        extensions: dict[str, Any] | Unset = UNSET
        if not isinstance(self.extensions, Unset):
            extensions = self.extensions.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if sku is not UNSET:
            field_dict["sku"] = sku
        if summary is not UNSET:
            field_dict["summary"] = summary
        if attributes is not UNSET:
            field_dict["attributes"] = attributes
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
        if status is not UNSET:
            field_dict["status"] = status
        if sort_order is not UNSET:
            field_dict["sort_order"] = sort_order
        if extensions is not UNSET:
            field_dict["extensions"] = extensions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_selling_product_variant_request_attributes import (
            UpdateSellingProductVariantRequestAttributes,  # noqa: PLC0415
        )
        from ..models.update_selling_product_variant_request_extensions import (
            UpdateSellingProductVariantRequestExtensions,  # noqa: PLC0415
        )

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        sku = d.pop("sku", UNSET)

        summary = d.pop("summary", UNSET)

        _attributes = d.pop("attributes", UNSET)
        attributes: UpdateSellingProductVariantRequestAttributes | Unset
        if isinstance(_attributes, Unset):
            attributes = UNSET
        else:
            attributes = UpdateSellingProductVariantRequestAttributes.from_dict(_attributes)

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

        _status = d.pop("status", UNSET)
        status: SellingProductStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = SellingProductStatus(_status)

        sort_order = d.pop("sort_order", UNSET)

        _extensions = d.pop("extensions", UNSET)
        extensions: UpdateSellingProductVariantRequestExtensions | Unset
        if isinstance(_extensions, Unset):
            extensions = UNSET
        else:
            extensions = UpdateSellingProductVariantRequestExtensions.from_dict(_extensions)

        update_selling_product_variant_request = cls(
            name=name,
            sku=sku,
            summary=summary,
            attributes=attributes,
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
            status=status,
            sort_order=sort_order,
            extensions=extensions,
        )

        update_selling_product_variant_request.additional_properties = d
        return update_selling_product_variant_request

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
