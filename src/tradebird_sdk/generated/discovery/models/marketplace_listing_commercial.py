from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.marketplace_listing_commercial_price_visibility import (
    MarketplaceListingCommercialPriceVisibility,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketplaceListingCommercial")


@_attrs_define
class MarketplaceListingCommercial:
    """
    Attributes:
        price_visibility (MarketplaceListingCommercialPriceVisibility):
        currency_code (str | Unset):
        amount_minor (int | Unset):
        min_amount_minor (int | Unset):
        max_amount_minor (int | Unset):
        sold_quantity (str | Unset):
        sold_unit_code (str | Unset):
    """

    price_visibility: MarketplaceListingCommercialPriceVisibility
    currency_code: str | Unset = UNSET
    amount_minor: int | Unset = UNSET
    min_amount_minor: int | Unset = UNSET
    max_amount_minor: int | Unset = UNSET
    sold_quantity: str | Unset = UNSET
    sold_unit_code: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        price_visibility = self.price_visibility.value

        currency_code = self.currency_code

        amount_minor = self.amount_minor

        min_amount_minor = self.min_amount_minor

        max_amount_minor = self.max_amount_minor

        sold_quantity = self.sold_quantity

        sold_unit_code = self.sold_unit_code

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "priceVisibility": price_visibility,
            }
        )
        if currency_code is not UNSET:
            field_dict["currencyCode"] = currency_code
        if amount_minor is not UNSET:
            field_dict["amountMinor"] = amount_minor
        if min_amount_minor is not UNSET:
            field_dict["minAmountMinor"] = min_amount_minor
        if max_amount_minor is not UNSET:
            field_dict["maxAmountMinor"] = max_amount_minor
        if sold_quantity is not UNSET:
            field_dict["soldQuantity"] = sold_quantity
        if sold_unit_code is not UNSET:
            field_dict["soldUnitCode"] = sold_unit_code

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        price_visibility = MarketplaceListingCommercialPriceVisibility(d.pop("priceVisibility"))

        currency_code = d.pop("currencyCode", UNSET)

        amount_minor = d.pop("amountMinor", UNSET)

        min_amount_minor = d.pop("minAmountMinor", UNSET)

        max_amount_minor = d.pop("maxAmountMinor", UNSET)

        sold_quantity = d.pop("soldQuantity", UNSET)

        sold_unit_code = d.pop("soldUnitCode", UNSET)

        marketplace_listing_commercial = cls(
            price_visibility=price_visibility,
            currency_code=currency_code,
            amount_minor=amount_minor,
            min_amount_minor=min_amount_minor,
            max_amount_minor=max_amount_minor,
            sold_quantity=sold_quantity,
            sold_unit_code=sold_unit_code,
        )

        marketplace_listing_commercial.additional_properties = d
        return marketplace_listing_commercial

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
