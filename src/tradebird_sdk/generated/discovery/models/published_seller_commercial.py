from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.published_seller_price_visibility import PublishedSellerPriceVisibility
from ..types import UNSET, Unset

T = TypeVar("T", bound="PublishedSellerCommercial")


@_attrs_define
class PublishedSellerCommercial:
    """
    Attributes:
        price_visibility (PublishedSellerPriceVisibility):
        currency_code (str | Unset):
        price_amount_minor (int | Unset):
        price_min_amount_minor (int | Unset):
        price_max_amount_minor (int | Unset):
        sold_quantity_value (str | Unset):
        sold_unit_code (str | Unset):
        price_base_quantity_value (str | Unset):
        price_base_unit_code (str | Unset):
        min_order_quantity_value (str | Unset):
        min_order_unit_code (str | Unset):
        pricing_note (str | Unset):
    """

    price_visibility: PublishedSellerPriceVisibility
    currency_code: str | Unset = UNSET
    price_amount_minor: int | Unset = UNSET
    price_min_amount_minor: int | Unset = UNSET
    price_max_amount_minor: int | Unset = UNSET
    sold_quantity_value: str | Unset = UNSET
    sold_unit_code: str | Unset = UNSET
    price_base_quantity_value: str | Unset = UNSET
    price_base_unit_code: str | Unset = UNSET
    min_order_quantity_value: str | Unset = UNSET
    min_order_unit_code: str | Unset = UNSET
    pricing_note: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        price_visibility = self.price_visibility.value

        currency_code = self.currency_code

        price_amount_minor = self.price_amount_minor

        price_min_amount_minor = self.price_min_amount_minor

        price_max_amount_minor = self.price_max_amount_minor

        sold_quantity_value = self.sold_quantity_value

        sold_unit_code = self.sold_unit_code

        price_base_quantity_value = self.price_base_quantity_value

        price_base_unit_code = self.price_base_unit_code

        min_order_quantity_value = self.min_order_quantity_value

        min_order_unit_code = self.min_order_unit_code

        pricing_note = self.pricing_note

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "price_visibility": price_visibility,
            }
        )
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

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        price_visibility = PublishedSellerPriceVisibility(d.pop("price_visibility"))

        currency_code = d.pop("currency_code", UNSET)

        price_amount_minor = d.pop("price_amount_minor", UNSET)

        price_min_amount_minor = d.pop("price_min_amount_minor", UNSET)

        price_max_amount_minor = d.pop("price_max_amount_minor", UNSET)

        sold_quantity_value = d.pop("sold_quantity_value", UNSET)

        sold_unit_code = d.pop("sold_unit_code", UNSET)

        price_base_quantity_value = d.pop("price_base_quantity_value", UNSET)

        price_base_unit_code = d.pop("price_base_unit_code", UNSET)

        min_order_quantity_value = d.pop("min_order_quantity_value", UNSET)

        min_order_unit_code = d.pop("min_order_unit_code", UNSET)

        pricing_note = d.pop("pricing_note", UNSET)

        published_seller_commercial = cls(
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
        )

        published_seller_commercial.additional_properties = d
        return published_seller_commercial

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
